"""
Main Entry Point for CrewAI GitHub Maintenance System
This script simulates GitHub webhook payloads and runs the appropriate crew.
"""

import json
from crew import (
    create_issue_triage_crew,
    create_pr_review_crew,
    create_full_maintenance_crew
)
from tools.github_tool import GitHubTool


# ==================== SIMULATED GITHUB PAYLOADS ====================

SAMPLE_ISSUE = {
    "type": "issue",
    "number": 42,
    "title": "App crashes when clicking save button",
    "body": """When I click the save button in the application, it crashes immediately.
    
Steps to reproduce:
1. Open the application
2. Fill in the form with data
3. Click the 'Save' button
4. Application crashes with no error message

Environment:
- OS: Ubuntu 22.04
- Python: 3.10
- App Version: 2.1.0

This is blocking my work and affecting multiple users in our team.""",
    "author": "user123",
    "labels": [],
    "created_at": "2025-10-07T10:30:00Z"
}

SAMPLE_ISSUE_FEATURE = {
    "type": "issue",
    "number": 43,
    "title": "Add dark mode support",
    "body": """It would be great to have a dark mode option for the application.
    
Many users work late at night and would appreciate a dark theme to reduce eye strain.

Suggested implementation:
- Add a toggle in settings
- Store preference in user config
- Apply dark theme to all UI components

This is a nice-to-have feature that would improve user experience.""",
    "author": "contributor456",
    "labels": [],
    "created_at": "2025-10-07T11:00:00Z"
}

SAMPLE_ISSUE_DOCS = {
    "type": "issue",
    "number": 44,
    "title": "Installation instructions are unclear",
    "body": """The README.md file doesn't clearly explain how to install dependencies.
    
The current instructions say 'pip install requirements.txt' which is incorrect.
It should be 'pip install -r requirements.txt'.

Also, there's no mention of Python version requirements.

Could someone update the documentation?""",
    "author": "newuser789",
    "labels": [],
    "created_at": "2025-10-07T11:30:00Z"
}

SAMPLE_PR = {
    "type": "pull_request",
    "number": 15,
    "title": "Fix database connection timeout issue",
    "body": """This PR fixes the database connection timeout that was causing crashes.

Changes:
- Added connection retry logic with exponential backoff
- Increased default timeout from 5s to 30s
- Added better error logging

Fixes issue #42""",
    "author": "developer_alice",
    "changed_files": [
        {
            "filename": "src/database.py",
            "status": "modified",
            "additions": 25,
            "deletions": 10,
            "patch": """
@@ -15,10 +15,25 @@ class Database:
     def connect(self):
-        self.conn = psycopg2.connect(
-            host=self.host,
-            timeout=5
-        )
+        max_retries = 3
+        retry_delay = 1
+        
+        for attempt in range(max_retries):
+            try:
+                self.conn = psycopg2.connect(
+                    host=self.host,
+                    timeout=30
+                )
+                logger.info("Database connected successfully")
+                return
+            except Exception as e:
+                logger.warning(f"Connection attempt {attempt + 1} failed: {e}")
+                if attempt < max_retries - 1:
+                    time.sleep(retry_delay)
+                    retry_delay *= 2
+                else:
+                    logger.error("Failed to connect to database after retries")
+                    raise
"""
        },
        {
            "filename": "tests/test_database.py",
            "status": "added",
            "additions": 30,
            "deletions": 0
        }
    ],
    "labels": [],
    "created_at": "2025-10-07T12:00:00Z"
}

SAMPLE_PR_NO_DOCS = {
    "type": "pull_request",
    "number": 16,
    "title": "Add new API endpoint for user preferences",
    "body": """Added a new REST API endpoint to manage user preferences.

Endpoint: POST /api/v1/preferences
Request body: {\"theme\": \"dark\", \"language\": \"en\"}

This implements the backend for the dark mode feature.""",
    "author": "developer_bob",
    "changed_files": [
        {
            "filename": "src/api/preferences.py",
            "status": "added",
            "additions": 50,
            "deletions": 0
        },
        {
            "filename": "src/api/__init__.py",
            "status": "modified",
            "additions": 2,
            "deletions": 0
        }
    ],
    "labels": [],
    "created_at": "2025-10-07T13:00:00Z"
}


# ==================== MAIN EXECUTION FUNCTIONS ====================

def run_issue_triage(issue_data: dict):
    """
    Run the issue triage workflow with the Community Manager Agent.
    
    Args:
        issue_data: Dictionary containing issue details
    """
    print("=" * 80)
    print("GITHUB ISSUE TRIAGE WORKFLOW")
    print("=" * 80)
    print(f"\nProcessing Issue #{issue_data['number']}: {issue_data['title']}")
    print("-" * 80)
    
    # Create and run the crew
    crew = create_issue_triage_crew(issue_data)
    result = crew.kickoff()
    
    print("\n" + "=" * 80)
    print("TRIAGE RESULT")
    print("=" * 80)
    print(result)
    
    # Save result to file
    output_file = f"issue_{issue_data['number']}_triage_result.txt"
    with open(output_file, "w", encoding="utf-8") as f:
        f.write(str(result))
    print(f"\nResult saved to: {output_file}")
    
    return result


def run_pr_review(pr_data: dict):
    """
    Run the Pull Request review workflow with Code Reviewer and Documentation Agent.
    
    Args:
        pr_data: Dictionary containing PR details
    """
    print("=" * 80)
    print("GITHUB PULL REQUEST REVIEW WORKFLOW")
    print("=" * 80)
    print(f"\nProcessing PR #{pr_data['number']}: {pr_data['title']}")
    print("-" * 80)
    
    # Create and run the crew
    crew = create_pr_review_crew(pr_data)
    result = crew.kickoff()
    
    print("\n" + "=" * 80)
    print("REVIEW RESULT")
    print("=" * 80)
    print(result)
    
    # Save result to file
    output_file = f"pr_{pr_data['number']}_review_result.txt"
    with open(output_file, "w", encoding="utf-8") as f:
        f.write(str(result))
    print(f"\nResult saved to: {output_file}")
    
    return result


def simulate_github_actions(result: dict, payload: dict):
    """
    Simulate GitHub actions based on crew results.
    
    Args:
        result: Result from the crew execution
        payload: Original GitHub payload
    """
    print("\n" + "=" * 80)
    print("SIMULATED GITHUB ACTIONS")
    print("=" * 80)
    
    github_tool = GitHubTool()
    repo = "owner/sample-repo"
    
    if payload["type"] == "issue":
        issue_number = payload["number"]
        
        # Simulate posting a comment
        comment_result = github_tool.post_comment(
            repo=repo,
            issue_number=issue_number,
            comment="Thank you for submitting this issue. Our team is reviewing it.",
            simulate=True
        )
        print("\n1. Post Comment:")
        print(json.dumps(comment_result, indent=2))
        
        # Simulate adding labels
        labels_result = github_tool.add_labels(
            repo=repo,
            issue_number=issue_number,
            labels=["triage", "needs-review"],
            simulate=True
        )
        print("\n2. Add Labels:")
        print(json.dumps(labels_result, indent=2))
    
    elif payload["type"] == "pull_request":
        pr_number = payload["number"]
        
        # Simulate posting a review comment
        comment_result = github_tool.post_comment(
            repo=repo,
            issue_number=pr_number,
            comment="Automated code review completed. Please see the analysis.",
            simulate=True
        )
        print("\n1. Post Review Comment:")
        print(json.dumps(comment_result, indent=2))


# ==================== MAIN ENTRY POINT ====================

def main():
    """
    Main entry point for the application.
    Demonstrates different scenarios with simulated GitHub payloads.
    """
    print("\n" + "=" * 80)
    print("CREWAI GITHUB MAINTENANCE SYSTEM")
    print("=" * 80)
    print("\nThis system demonstrates automated GitHub repository maintenance")
    print("using a multi-agent CrewAI system.\n")
    
    # Scenario 1: Issue Triage (Bug Report)
    print("\n" + "=" * 80)
    print("SCENARIO 1: Bug Report Issue")
    print("=" * 80)
    result1 = run_issue_triage(SAMPLE_ISSUE)
    simulate_github_actions({"result": result1}, SAMPLE_ISSUE)
    
    print("\n\n" + "=" * 80)
    print("Press Enter to continue to next scenario...")
    print("=" * 80)
    input()
    
    # Scenario 2: Issue Triage (Feature Request)
    print("\n" + "=" * 80)
    print("SCENARIO 2: Feature Request Issue")
    print("=" * 80)
    result2 = run_issue_triage(SAMPLE_ISSUE_FEATURE)
    simulate_github_actions({"result": result2}, SAMPLE_ISSUE_FEATURE)
    
    print("\n\n" + "=" * 80)
    print("Press Enter to continue to next scenario...")
    print("=" * 80)
    input()
    
    # Scenario 3: Issue Triage (Documentation)
    print("\n" + "=" * 80)
    print("SCENARIO 3: Documentation Issue")
    print("=" * 80)
    result3 = run_issue_triage(SAMPLE_ISSUE_DOCS)
    simulate_github_actions({"result": result3}, SAMPLE_ISSUE_DOCS)
    
    print("\n\n" + "=" * 80)
    print("Press Enter to continue to PR review scenarios...")
    print("=" * 80)
    input()
    
    # Scenario 4: Pull Request Review (With Tests)
    print("\n" + "=" * 80)
    print("SCENARIO 4: Pull Request with Tests")
    print("=" * 80)
    result4 = run_pr_review(SAMPLE_PR)
    simulate_github_actions({"result": result4}, SAMPLE_PR)
    
    print("\n\n" + "=" * 80)
    print("Press Enter to continue to final scenario...")
    print("=" * 80)
    input()
    
    # Scenario 5: Pull Request Review (Missing Documentation)
    print("\n" + "=" * 80)
    print("SCENARIO 5: Pull Request Missing Documentation")
    print("=" * 80)
    result5 = run_pr_review(SAMPLE_PR_NO_DOCS)
    simulate_github_actions({"result": result5}, SAMPLE_PR_NO_DOCS)
    
    print("\n\n" + "=" * 80)
    print("ALL SCENARIOS COMPLETED")
    print("=" * 80)
    print("\nCheck the generated *_result.txt files for detailed outputs.")


if __name__ == "__main__":
    main()

