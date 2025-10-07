# CrewAI GitHub Maintenance System

An automated multi-agent system built with CrewAI that handles GitHub repository maintenance tasks including issue triage, code review, and documentation verification.

## Overview

This project implements a production-ready multi-agent system that automates the initial maintenance and quality checks for GitHub repositories. The system is designed to be triggered by GitHub webhooks and can handle various repository events.

## The Agent Crew

The system consists of three specialized AI agents:

1. **Community Manager Agent** - Triages and categorizes new GitHub Issues, assigns priorities, and drafts professional acknowledgment responses
2. **Code Reviewer Agent** - Analyzes Pull Requests for code quality, PEP 8 compliance, and potential bugs
3. **Documentation Agent** - Ensures code changes have corresponding documentation updates and maintains documentation quality

## Key Features

- **Automated Issue Triage**: Categorizes issues, assigns priorities, and drafts responses
- **Code Quality Review**: Checks PRs for PEP 8 compliance, bugs, and code quality
- **Documentation Verification**: Ensures all code changes are properly documented
- **GitHub Integration**: Ready to connect with GitHub API via webhooks
- **Simulation Mode**: Test the system without making actual GitHub API calls
- **Structured Outputs**: JSON-formatted results for easy integration

## Prerequisites

- Python 3.8 or higher
- Google API key (for Gemini AI model)
- Optional: GitHub Personal Access Token (for real API integration)

## Installation

1. **Clone or download this project**

2. **Create and activate virtual environment**:
```bash
cd "/path/to/crew AI agentic assignment"
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install required packages**:
```bash
pip install -r requirements.txt
```

4. **Set up your environment variables**:
Create a `.env` file in the project root:
```bash
# Required
GOOGLE_API_KEY=your_google_api_key_here

# Optional (for real GitHub integration)
GITHUB_TOKEN=your_github_token_here
```

## Usage

### Quick Start (Simulation Mode)

Run the main script to see all scenarios in action:
```bash
python main.py
```

This will demonstrate:
- Issue triage for bug reports
- Issue triage for feature requests
- Issue triage for documentation issues
- Pull request code review
- Documentation verification

### Individual Scenarios

You can also run specific scenarios by modifying `main.py` or creating custom scripts:

```python
from crew import create_issue_triage_crew

# Your custom issue data
issue = {
    "number": 1,
    "title": "Custom Issue",
    "body": "Issue description..."
}

# Run the crew
crew = create_issue_triage_crew(issue)
result = crew.kickoff()
print(result)
```

## Project Structure

```
crew AI agentic assignment/
├── crew.py                 # Agent and task definitions
├── main.py                 # Main entry point with sample scenarios
├── tools/
│   ├── __init__.py
│   └── github_tool.py      # GitHub API integration tool
├── venv/                   # Virtual environment
├── .env                    # Environment variables (not in git)
├── requirements.txt        # Python dependencies
└── README.md              # Documentation
```

## Agent Details

### 1. Community Manager Agent

**Responsibilities:**
- Categorize issues (Bug, Feature Request, Documentation, Question, Other)
- Assign priority (Low, Medium, High, Critical)
- Draft professional acknowledgment responses
- Suggest appropriate labels

**Output Format:**
```json
{
  "issue_number": 42,
  "category": "Bug",
  "priority": "High",
  "suggested_labels": ["bug", "needs-investigation"],
  "draft_response": "Thank you for reporting this issue...",
  "reasoning": "Categorized as bug because..."
}
```

### 2. Code Reviewer Agent

**Responsibilities:**
- Assess code quality (Pass/Needs Improvement/Fail)
- Check PEP 8 compliance
- Identify potential bugs and security issues
- Provide specific, actionable feedback

**Output Format:**
```json
{
  "pr_number": 15,
  "status": "Pass",
  "pep8_compliance": "Compliant",
  "potential_issues": [],
  "feedback_points": [...],
  "should_proceed": true,
  "summary": "Code quality is good..."
}
```

### 3. Documentation Agent

**Responsibilities:**
- Verify documentation updates for code changes
- Assess documentation quality
- Draft requests for missing documentation
- Generate documentation templates

**Output Format:**
```json
{
  "pr_number": 16,
  "requires_documentation": true,
  "documentation_present": false,
  "missing_documentation": ["README update", "API docs"],
  "draft_comment": "Please add documentation...",
  "recommendation": "Request Changes"
}
```

## Customization

### Adding Custom Agents

Edit `crew.py` to add new agents:
```python
new_agent = Agent(
    role="Your Role",
    goal="Your goal",
    backstory="Your backstory...",
    verbose=True,
    allow_delegation=False,
    llm=llm
)
```

### Creating Custom Tasks

Define task functions in `crew.py`:
```python
def create_custom_task(data: dict) -> Task:
    return Task(
        description="Task description...",
        agent=your_agent,
        expected_output="Expected output format"
    )
```

### GitHub Webhook Integration (Future)

The system is designed to be triggered by GitHub webhooks. To deploy:

1. Set up a Flask/FastAPI server
2. Configure webhook endpoint
3. Parse GitHub webhook payload
4. Route to appropriate crew function
5. Post results back to GitHub via API

## Sample Output Files

When you run `main.py`, the system generates result files:
- `issue_42_triage_result.txt`
- `issue_43_triage_result.txt`
- `pr_15_review_result.txt`
- etc.

## Troubleshooting

If you encounter issues:

1. **Import Errors**: Ensure all dependencies are installed correctly
   ```bash
   pip install -r requirements.txt
   ```

2. **API Key Issues**: Verify your Google API key is set in `.env` file
   ```bash
   echo $GOOGLE_API_KEY  # Should display your key
   ```

3. **Python Version**: Check that you're using Python 3.8 or higher
   ```bash
   python --version
   ```

4. **Virtual Environment**: Make sure venv is activated
   ```bash
   source venv/bin/activate  # You should see (venv) in prompt
   ```

## Development Roadmap

- [x] Core multi-agent system
- [x] Issue triage functionality
- [x] Code review capabilities
- [x] Documentation verification
- [x] Simulation mode
- [ ] Flask webhook server
- [ ] Real GitHub API integration
- [ ] Cloud deployment (AWS Lambda / Google Cloud Functions)
- [ ] Advanced code analysis with AST parsing
- [ ] Security vulnerability scanning

## Learn More

- [CrewAI Documentation](https://docs.crewai.com/)
- [LangChain Documentation](https://python.langchain.com/)
- [GitHub API Documentation](https://docs.github.com/en/rest)
- [Google Gemini AI](https://ai.google.dev/)

## Contributing

This is an educational and demonstration project. Feel free to fork and extend it for your needs.

## License

This is an educational project for learning the CrewAI framework and multi-agent systems.

