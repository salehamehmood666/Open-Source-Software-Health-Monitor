# 🚀 How to Run the Streamlit Playground

## Quick Start

### 1. Activate Virtual Environment
```bash
cd "/home/saleha-mehmood/Downloads/crew AI agentic assignment"
source venv/bin/activate
```

### 2. Launch the App
```bash
streamlit run app.py
```

The app will automatically open in your browser at `http://localhost:8501`

## 🎮 Using the Playground

### Method 1: Quick Test Cases (Sidebar)
1. Look at the sidebar on the left
2. Click one of the "Load" buttons:
   - **Critical Bug** - Tests high-priority issue detection
   - **Feature Request** - Tests low-priority categorization
   - **Documentation Issue** - Tests doc-related triage
3. Click "🚀 Run Agent Triage"
4. Review the analysis

### Method 2: Manual Input
1. Enter your own **Issue Title** in the text field
2. Describe the issue in the **Issue Description** text area
3. (Optional) Adjust advanced options
4. Click "🚀 Run Agent Triage"
5. View the structured results:
   - **Category** (Bug, Feature Request, etc.)
   - **Priority** (Critical, High, Medium, Low)
   - **Suggested Labels**
   - **Draft Response**
   - **Agent Reasoning**

## 📊 Expected Output Format

When the agent successfully analyzes an issue, you'll see:

```
📊 Triage Results
┌─────────────┬──────────────┬───────────────────┐
│ Category    │ Priority     │ Suggested Labels  │
│ 🐛 Bug      │ 🔴 Critical  │ 🏷️ 4             │
└─────────────┴──────────────┴───────────────────┘

🏷️ Suggested Labels
[bug] [critical] [windows] [data-loss]

💬 Draft Response
Thank you for reporting this critical issue...

🧠 Agent Reasoning
Categorized as Bug - Critical priority due to...
```

## ⚠️ Known Issue: LLM Configuration

Currently, the system has an LLM configuration challenge with the Google API key. You may see an error like:

```
❌ Error: LLM Provider NOT provided...
```

### Solutions:

#### Option 1: Use OpenAI (Recommended)
1. Get API key from https://platform.openai.com/api-keys
2. Add to `.env`:
   ```
   OPENAI_API_KEY=sk-your-key-here
   ```
3. Update `crew.py` lines 28-31:
   ```python
   os.environ["OPENAI_API_KEY"] = os.getenv("OPENAI_API_KEY")
   llm = LLM(
       model="gpt-4o-mini",
       temperature=0.7
   )
   ```
4. Restart the app

#### Option 2: Use Anthropic Claude
1. Get key from https://console.anthropic.com
2. Add to `.env`:
   ```
   ANTHROPIC_API_KEY=sk-ant-your-key-here
   ```
3. Update `crew.py`:
   ```python
   os.environ["ANTHROPIC_API_KEY"] = os.getenv("ANTHROPIC_API_KEY")
   llm = LLM(
       model="claude-3-haiku-20240307",
       temperature=0.7
   )
   ```
4. Restart the app

## 🎯 Testing Specific Scenarios

### Test Case 1: Critical Bug (Expected: High/Critical Priority)
```
Title: Critical: Application crashes on save settings button
Body: The entire application closes unexpectedly when I click save. 
      This happens every time on Windows 11. I lost all my work.

Expected Output:
- Category: Bug
- Priority: Critical or High
- Labels: bug, critical, windows, data-loss
```

### Test Case 2: Feature Request (Expected: Low Priority)
```
Title: Suggestion: Add dark mode theme option
Body: The application looks great, but an option for a dark mode 
      would be easier on the eyes, especially late at night. 
      No rush, just a suggestion.

Expected Output:
- Category: Feature Request
- Priority: Low
- Labels: enhancement, ui/ux, feature-request
```

## 🛠️ Troubleshooting

### App Won't Start
```bash
# Make sure you're in the right directory
cd "/home/saleha-mehmood/Downloads/crew AI agentic assignment"

# Activate virtual environment
source venv/bin/activate

# Verify streamlit is installed
pip show streamlit

# Try running again
streamlit run app.py
```

### Port Already in Use
```bash
# Run on a different port
streamlit run app.py --server.port 8502
```

### Import Errors
```bash
# Reinstall dependencies
pip install -r requirements.txt
```

## 📱 App Features

- ✅ **Clean, Modern UI** - Professional interface with custom styling
- ✅ **Quick Test Cases** - Pre-loaded scenarios in sidebar
- ✅ **Real-time Analysis** - Live agent execution
- ✅ **Structured Output** - Metrics, labels, and formatted responses
- ✅ **Error Handling** - Clear error messages with troubleshooting
- ✅ **Responsive Design** - Works on different screen sizes
- ✅ **Documentation** - Built-in help and links

## 🔄 Stopping the App

Press `Ctrl + C` in the terminal to stop the Streamlit server.

## 📚 Additional Resources

- [Streamlit Documentation](https://docs.streamlit.io/)
- [CrewAI Documentation](https://docs.crewai.com/)
- Project README: `README.md`
- Setup Guide: `SETUP_NOTES.md`
- Verification Summary: `VERIFICATION_SUMMARY.md`

---

**Ready to Test?** Run `streamlit run app.py` and start triaging issues! 🚀

