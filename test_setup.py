"""
Quick test script to verify the CrewAI setup is working correctly.
This tests a single scenario: Community Manager triaging a simple issue.
"""

from crew import create_issue_triage_crew
from tools.github_tool import GitHubTool
import json

# Simple test issue
TEST_ISSUE = {
    "type": "issue",
    "number": 1,
    "title": "Test issue for setup verification",
    "body": "This is a simple test to verify the CrewAI system is working correctly.",
    "author": "test_user",
    "labels": [],
    "created_at": "2025-10-07T10:00:00Z"
}

def test_github_tool():
    """Test the GitHub tool in simulation mode."""
    print("=" * 60)
    print("Testing GitHub Tool")
    print("=" * 60)
    
    tool = GitHubTool()
    
    # Test posting a comment
    result = tool.post_comment(
        repo="test/repo",
        issue_number=1,
        comment="Test comment",
        simulate=True
    )
    print("\nComment simulation:")
    print(json.dumps(result, indent=2))
    
    # Test adding labels
    result = tool.add_labels(
        repo="test/repo",
        issue_number=1,
        labels=["test", "automated"],
        simulate=True
    )
    print("\nLabel simulation:")
    print(json.dumps(result, indent=2))
    
    print("\n✓ GitHub tool test passed!\n")


def test_community_manager():
    """Test the Community Manager Agent with a simple issue."""
    print("=" * 60)
    print("Testing Community Manager Agent")
    print("=" * 60)
    print(f"\nProcessing Test Issue: {TEST_ISSUE['title']}")
    print("-" * 60)
    
    try:
        # Create and run the crew
        crew = create_issue_triage_crew(TEST_ISSUE)
        print("\n✓ Crew created successfully!")
        print("✓ Starting crew execution...\n")
        
        result = crew.kickoff()
        
        print("\n" + "=" * 60)
        print("RESULT")
        print("=" * 60)
        print(result)
        
        print("\n✓ Community Manager test passed!")
        return True
        
    except Exception as e:
        print(f"\n✗ Error during test: {str(e)}")
        print("\nPlease check:")
        print("1. GOOGLE_API_KEY is set in .env file")
        print("2. All dependencies are installed")
        print("3. Virtual environment is activated")
        return False


def main():
    """Run all tests."""
    print("\n" + "=" * 60)
    print("CREWAI SETUP VERIFICATION")
    print("=" * 60)
    print()
    
    # Test 1: GitHub Tool
    test_github_tool()
    
    # Test 2: Community Manager Agent
    success = test_community_manager()
    
    print("\n" + "=" * 60)
    if success:
        print("✓ ALL TESTS PASSED!")
        print("=" * 60)
        print("\nYour CrewAI system is set up correctly!")
        print("You can now run: python main.py")
    else:
        print("✗ TESTS FAILED")
        print("=" * 60)
        print("\nPlease fix the issues above before running main.py")
    print()


if __name__ == "__main__":
    main()

