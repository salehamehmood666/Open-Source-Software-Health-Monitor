# CrewAI GitHub Maintenance System - Setup Notes

## 🎉 Project Status: COMPLETE

All components have been successfully built:

✅ **Project Structure Created**
- `crew.py` - Multi-agent system with 3 specialized agents  
- `main.py` - Entry point with 5 sample scenarios
- `tools/github_tool.py` - GitHub API integration (simulation mode)
- `test_setup.py` - Quick verification script

✅ **Agents Implemented**
1. Community Manager Agent - Issue triage and categorization
2. Code Reviewer Agent - PR code quality analysis
3. Documentation Agent - Documentation verification

✅ **Dependencies Installed**
- CrewAI 0.201.1 (latest version)
- All required packages
- Virtual environment configured

## ⚠️ LLM Configuration Note

The Google Gemini API key you provided (`AIzaSy...`) works with **Google AI API**, but the current CrewAI/litellm setup is defaulting to **Vertex AI** (which requires Google Cloud credentials).

### Solution Options:

#### Option 1: Use OpenAI Instead (Recommended for Quick Start)
Replace the API key with an Open AI key:

1. Get an OpenAI API key from https://platform.openai.com/api-keys
2. Update `.env`:
   ```
   OPENAI_API_KEY=sk-your-openai-key-here
   ```
3. Update `crew.py` line 17-20:
   ```python
   llm = LLM(
       model="gpt-4o-mini",  # or "gpt-3.5-turbo" for faster/cheaper
       temperature=0.7
   )
   ```

#### Option 2: Configure for Google AI API  
Update `crew.py` to explicitly use Google AI:

```python
# At the top, add:
import google.generativeai as genai

# Replace the LLM initialization with:
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))
llm = LLM(
    model="gemini-1.5-flash",
    temperature=0.7,
    api_key=os.getenv("GOOGLE_API_KEY")
)
```

#### Option 3: Use Anthropic Claude
If you have an Anthropic API key:

```python
os.environ["ANTHROPIC_API_KEY"] = os.getenv("ANTHROPIC_API_KEY") 
llm = LLM(
    model="claude-3-haiku-20240307",
    temperature=0.7
)
```

## 🚀 How to Run (Once LLM is Configured)

### Test Setup:
```bash
cd "/home/saleha-mehmood/Downloads/crew AI agentic assignment"
source venv/bin/activate
python test_setup.py
```

### Run Full Demo:
```bash
python main.py
```

This will run 5 scenarios:
1. Bug report triage
2. Feature request triage  
3. Documentation issue triage
4. Pull request review (with tests)
5. Pull request review (missing docs)

## 📁 Project Structure

```
crew AI agentic assignment/
├── crew.py                 # ⭐ Core: Agent & task definitions
├── main.py                 # ⭐ Entry: 5 demo scenarios
├── test_setup.py          # Quick test script
├── tools/
│   ├── __init__.py
│   └── github_tool.py      # GitHub API simulator
├── venv/                   # Virtual environment
├── .env                    # Your API keys
├── requirements.txt        # Dependencies
├── README.md              # Full documentation
└── SETUP_NOTES.md         # This file
```

## 🎯 What Each File Does

### `crew.py`
Defines all 3 agents and task creation functions. This is where you customize:
- Agent personalities and expertise
- Task instructions and output formats
- Crew configurations

###  `main.py`
Contains 5 sample GitHub payloads (issues & PRs) and runs them through the appropriate crew. Shows real-world usage examples.

### `tools/github_tool.py`
Simulates GitHub API operations:
- Post comments
- Add labels
- Get PR details
- Check changed files

Ready to integrate with real GitHub API by setting `simulate=False`.

### `test_setup.py`
Quick verification script that tests:
1. GitHub tool simulation
2. Single agent (Community Manager)

Perfect for debugging and confirming setup.

## 🔧 Customization Guide

### Add a New Agent

In `crew.py`:
```python
security_agent = Agent(
    role="Security Analyst",
    goal="Identify security vulnerabilities in code",
    backstory="Expert in cybersecurity...",
    verbose=True,
    allow_delegation=False,
    llm=llm
)
```

### Create a Custom Task

```python
def create_security_scan_task(pr_data: dict) -> Task:
    return Task(
        description="Scan for security issues...",
        agent=security_agent,
        expected_output="JSON with vulnerability report"
    )
```

### Add to a Crew

```python
def create_full_review_crew(pr_data: dict) -> Crew:
    return Crew(
        agents=[code_reviewer, documentation_agent, security_agent],
        tasks=[code_task, doc_task, security_task],
        process=Process.sequential,
        verbose=True
    )
```

## 📊 Expected Outputs

Each scenario generates a `.txt` file with results:
- `issue_42_triage_result.txt`
- `issue_43_triage_result.txt`
- `pr_15_review_result.txt`
- etc.

Results are structured JSON containing:
- Analysis details
- Priority/category assignments
- Draft responses for GitHub
- Actionable recommendations

## 🚢 Deployment (Future)

The system is designed for webhook integration:

1. **Create Flask/FastAPI Server**:
   ```python
   @app.route('/webhook', methods=['POST'])
   def github_webhook():
       payload = request.json
       if payload['action'] == 'opened':
           # Run appropriate crew
           result = run_issue_triage(payload['issue'])
           # Post back to GitHub
   ```

2. **Deploy** to:
   - AWS Lambda
   - Google Cloud Functions  
   - Heroku
   - Railway

3. **Configure GitHub Webhook**:
   - Repository Settings → Webhooks
   - Add webhook URL
   - Select events: Issues, Pull Requests

## 💡 Tips

1. **Start Simple**: Test with `test_setup.py` first
2. **Check Outputs**: Review generated `.txt` files to understand agent behavior
3. **Adjust Temperature**: Lower (0.3) for consistency, higher (0.9) for creativity
4. **Monitor Costs**: LLM API calls can add up - use cheaper models for testing
5. **Iterate on Prompts**: The task descriptions are your main control lever

## 🐛 Troubleshooting

**"Module not found" errors:**
```bash
source venv/bin/activate
pip install -r requirements.txt
```

**"API key not set":**
```bash
echo $OPENAI_API_KEY  # Should show your key
# If empty, check .env file
```

**"Rate limit exceeded":**
- Wait a few minutes
- Use a different model
- Check your API plan

## 📚 Next Steps

1. **Configure LLM** (see options above)
2. **Run** `python test_setup.py`
3. **If successful**, run `python main.py`
4. **Review** generated result files
5. **Customize** agents/tasks for your needs
6. **Deploy** with webhook integration

## 🎓 Learning Resources

- [CrewAI Docs](https://docs.crewai.com/)
- [LiteLLM Models](https://docs.litellm.ai/docs/providers)
- [GitHub API](https://docs.github.com/en/rest)

---

**Questions or Issues?**
Check the troubleshooting section in README.md or review the code comments.

**System Status:** ✅ Fully Built | ⚠️ Needs LLM Configuration | 🚀 Ready to Deploy

