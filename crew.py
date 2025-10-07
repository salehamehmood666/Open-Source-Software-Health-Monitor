"""
CrewAI GitHub Maintenance System
This module defines the multi-agent crew for automating GitHub repository maintenance.
"""

from crewai import Agent, Task, Crew, Process, LLM
from dotenv import load_dotenv
import os
import json
import google.generativeai as genai

# Load environment variables
load_dotenv()

# Initialize Google Generative AI
google_api_key = os.getenv("GOOGLE_API_KEY")
if not google_api_key:
    raise ValueError("GOOGLE_API_KEY not found in environment variables. Please set it in your .env file.")

# Configure Google Generative AI
genai.configure(api_key=google_api_key)

# Set up for litellm - use the google_genai/ prefix for Google AI API (not Vertex AI)
os.environ["GEMINI_API_KEY"] = google_api_key

# Initialize the language model using CrewAI's LLM class
# Using google_genai prefix tells litellm to use Google AI API instead of Vertex AI
llm = LLM(
    model="google_genai/gemini-pro",  # google_genai prefix for Google AI API
    temperature=0.7
)


# ==================== AGENTS ====================

# 1. Community Manager Agent
community_manager = Agent(
    role="GitHub Community Manager",
    goal="Triage and categorize new GitHub Issues, assign priority, and draft professional acknowledgment responses",
    backstory="""You are an experienced community manager for open-source projects.
    You excel at understanding user needs, categorizing issues accurately, and communicating
    with empathy and professionalism. You know how to prioritize issues based on their impact
    and urgency, and you always make contributors feel valued and heard.""",
    verbose=True,
    allow_delegation=False,
    llm=llm
)

# 2. Code Reviewer Agent
code_reviewer = Agent(
    role="Senior Code Reviewer",
    goal="Analyze Pull Requests for code quality, adherence to Python PEP 8 standards, and potential bugs",
    backstory="""You are a meticulous senior software engineer with years of experience
    in code review and quality assurance. You have a keen eye for detail and can spot
    potential bugs, security issues, and style violations. You believe in constructive
    feedback and always provide specific, actionable suggestions for improvement.
    You are well-versed in Python best practices and PEP 8 style guidelines.""",
    verbose=True,
    allow_delegation=False,
    llm=llm
)

# 3. Documentation Agent
documentation_agent = Agent(
    role="Documentation Specialist",
    goal="Ensure all code changes have corresponding documentation updates and maintain documentation quality",
    backstory="""You are a technical writer and documentation expert who understands
    that good documentation is crucial for project success. You review code changes
    and ensure they are properly documented in README files, docstrings, and dedicated
    documentation folders. You draft clear, concise documentation requests and can
    generate documentation templates when needed.""",
    verbose=True,
    allow_delegation=False,
    llm=llm
)


# ==================== TASK DEFINITIONS ====================

def create_issue_triage_task(issue_data: dict) -> Task:
    """
    Create a task for the Community Manager to triage a new issue.
    
    Args:
        issue_data: Dictionary containing issue title, body, and metadata
    
    Returns:
        Task object for issue triaging
    """
    issue_title = issue_data.get("title", "Untitled Issue")
    issue_body = issue_data.get("body", "No description provided")
    issue_number = issue_data.get("number", 0)
    
    return Task(
        description=f"""Analyze the following GitHub Issue and provide a complete triage:
        
Issue #{issue_number}: {issue_title}

Issue Description:
{issue_body}

Your task is to:
1. Determine the issue type (Bug, Feature Request, Documentation, Question, Other)
2. Assign a priority level (Low, Medium, High, Critical)
3. Draft a professional, welcoming acknowledgment response for the user
4. Suggest appropriate labels to add to the issue
5. Provide reasoning for your categorization and priority assignment

Output your analysis in the following JSON format:
{{
    "issue_number": {issue_number},
    "category": "Bug/Feature Request/Documentation/Question/Other",
    "priority": "Low/Medium/High/Critical",
    "suggested_labels": ["label1", "label2"],
    "draft_response": "Your professional response here",
    "reasoning": "Explanation of your decisions"
}}""",
        agent=community_manager,
        expected_output="A structured JSON analysis with category, priority, labels, draft response, and reasoning"
    )


def create_code_review_task(pr_data: dict) -> Task:
    """
    Create a task for the Code Reviewer to analyze a Pull Request.
    
    Args:
        pr_data: Dictionary containing PR details, changed files, and code content
    
    Returns:
        Task object for code review
    """
    pr_title = pr_data.get("title", "Untitled PR")
    pr_body = pr_data.get("body", "No description provided")
    pr_number = pr_data.get("number", 0)
    changed_files = pr_data.get("changed_files", [])
    
    files_info = "\n".join([f"- {f['filename']} ({f.get('status', 'modified')})" for f in changed_files])
    
    return Task(
        description=f"""Review the following Pull Request for code quality and standards:

PR #{pr_number}: {pr_title}

PR Description:
{pr_body}

Changed Files:
{files_info}

Your task is to:
1. Assess overall code quality (Pass/Needs Improvement/Fail)
2. Check for PEP 8 compliance (if Python code)
3. Identify potential bugs or security issues
4. Provide specific, actionable feedback
5. Decide if this PR should proceed to the next review stage

Output your review in the following JSON format:
{{
    "pr_number": {pr_number},
    "status": "Pass/Needs Improvement/Fail",
    "pep8_compliance": "Compliant/Minor Issues/Major Issues",
    "potential_issues": ["issue1", "issue2"],
    "feedback_points": [
        {{"file": "filename", "line": 0, "issue": "description", "suggestion": "fix"}},
    ],
    "should_proceed": true/false,
    "summary": "Overall assessment"
}}""",
        agent=code_reviewer,
        expected_output="A detailed JSON code review with status, compliance check, issues, feedback, and recommendation"
    )


def create_documentation_check_task(pr_data: dict, code_review_result: str = "") -> Task:
    """
    Create a task for the Documentation Agent to check documentation updates.
    
    Args:
        pr_data: Dictionary containing PR details and changed files
        code_review_result: Optional result from the code review task
    
    Returns:
        Task object for documentation verification
    """
    pr_title = pr_data.get("title", "Untitled PR")
    pr_number = pr_data.get("number", 0)
    changed_files = pr_data.get("changed_files", [])
    
    files_list = ", ".join([f['filename'] for f in changed_files])
    
    return Task(
        description=f"""Check if the Pull Request has appropriate documentation updates:

PR #{pr_number}: {pr_title}

Changed Files: {files_list}

Code Review Result (if available):
{code_review_result or "Not yet available"}

Your task is to:
1. Determine if this PR requires documentation updates (based on the type of changes)
2. Check if documentation files (README.md, /docs, docstrings) were updated
3. Assess the quality of documentation updates (if present)
4. Draft a comment requesting documentation updates (if needed)
5. Generate a documentation template or suggestions

Output your analysis in the following JSON format:
{{
    "pr_number": {pr_number},
    "requires_documentation": true/false,
    "documentation_present": true/false,
    "documentation_quality": "Good/Adequate/Insufficient/None",
    "missing_documentation": ["README update", "docstrings", "API docs"],
    "draft_comment": "Comment requesting documentation updates",
    "documentation_template": "Suggested documentation content",
    "recommendation": "Approve/Request Changes/Block"
}}""",
        agent=documentation_agent,
        expected_output="A comprehensive JSON analysis of documentation status with recommendations and draft comment"
    )


# ==================== CREW DEFINITION ====================

def create_issue_triage_crew(issue_data: dict) -> Crew:
    """
    Create a crew focused on triaging GitHub Issues.
    This crew uses only the Community Manager Agent.
    
    Args:
        issue_data: Dictionary containing issue details
    
    Returns:
        Configured Crew object
    """
    triage_task = create_issue_triage_task(issue_data)
    
    return Crew(
        agents=[community_manager],
        tasks=[triage_task],
        process=Process.sequential,
        verbose=True
    )


def create_pr_review_crew(pr_data: dict) -> Crew:
    """
    Create a crew for comprehensive Pull Request review.
    This crew uses all three agents in sequence.
    
    Args:
        pr_data: Dictionary containing PR details
    
    Returns:
        Configured Crew object
    """
    code_review_task = create_code_review_task(pr_data)
    doc_check_task = create_documentation_check_task(pr_data)
    
    return Crew(
        agents=[code_reviewer, documentation_agent],
        tasks=[code_review_task, doc_check_task],
        process=Process.sequential,
        verbose=True
    )


def create_full_maintenance_crew(pr_data: dict) -> Crew:
    """
    Create a complete maintenance crew with all agents.
    Used for comprehensive PR review including all checks.
    
    Args:
        pr_data: Dictionary containing PR details
    
    Returns:
        Configured Crew object with all three agents
    """
    code_review_task = create_code_review_task(pr_data)
    doc_check_task = create_documentation_check_task(pr_data)
    
    return Crew(
        agents=[code_reviewer, documentation_agent, community_manager],
        tasks=[code_review_task, doc_check_task],
        process=Process.sequential,
        verbose=True
    )

