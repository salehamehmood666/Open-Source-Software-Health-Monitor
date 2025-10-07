"""
Verification Script for Community Manager Agent
Tests two distinct scenarios: High Priority Bug and Low Priority Feature Request
"""

from crew import create_issue_triage_crew
import json

print("=" * 80)
print("COMMUNITY MANAGER AGENT VERIFICATION")
print("=" * 80)
print()

# TEST CASE 1: High Priority Bug
print("=" * 80)
print("TEST CASE 1: HIGH PRIORITY BUG")
print("=" * 80)
print()

test_payload_1 = {
    "type": "issue",
    "number": 101,
    "title": "Critical: Application crashes on save settings button",
    "body": "The entire application closes unexpectedly when I click save. This happens every time on Windows 11. I lost all my work.",
    "author": "frustrated_user",
    "labels": [],
    "created_at": "2025-10-07T15:00:00Z"
}

print(f"Title: {test_payload_1['title']}")
print(f"Body: {test_payload_1['body']}")
print()
print("Running Community Manager Agent...")
print("-" * 80)

try:
    crew1 = create_issue_triage_crew(test_payload_1)
    result1 = crew1.kickoff()
    
    print()
    print("=" * 80)
    print("RESULT - TEST CASE 1")
    print("=" * 80)
    print(result1)
    print()
    
except Exception as e:
    print(f"Error in Test Case 1: {str(e)}")
    print()

print()
print("=" * 80)
print("---")
print("=" * 80)
print()

# TEST CASE 2: Low Priority Feature Request
print("=" * 80)
print("TEST CASE 2: LOW PRIORITY FEATURE REQUEST")
print("=" * 80)
print()

test_payload_2 = {
    "type": "issue",
    "number": 102,
    "title": "Suggestion: Add dark mode theme option",
    "body": "The application looks great, but an option for a dark mode would be easier on the eyes, especially late at night. No rush, just a suggestion.",
    "author": "helpful_user",
    "labels": [],
    "created_at": "2025-10-07T15:30:00Z"
}

print(f"Title: {test_payload_2['title']}")
print(f"Body: {test_payload_2['body']}")
print()
print("Running Community Manager Agent...")
print("-" * 80)

try:
    crew2 = create_issue_triage_crew(test_payload_2)
    result2 = crew2.kickoff()
    
    print()
    print("=" * 80)
    print("RESULT - TEST CASE 2")
    print("=" * 80)
    print(result2)
    print()
    
except Exception as e:
    print(f"Error in Test Case 2: {str(e)}")
    print()

print()
print("=" * 80)
print("VERIFICATION COMPLETE")
print("=" * 80)

