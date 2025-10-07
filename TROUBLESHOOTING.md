# 🔧 Streamlit App Troubleshooting Guide

## Common Issues and Solutions

### Issue 1: "Page is not loading" / "Cannot connect"

**Symptoms:**
- Browser shows "This site can't be reached"
- Connection timeout
- Page keeps loading forever

**Solutions:**

#### Solution A: Start the App Correctly
```bash
# 1. Open terminal
# 2. Navigate to project directory
cd "/home/saleha-mehmood/Downloads/crew AI agentic assignment"

# 3. Activate virtual environment
source venv/bin/activate

# 4. Run the app
streamlit run app.py

# 5. Wait for this message:
#    "You can now view your Streamlit app in your browser."
#    "Local URL: http://localhost:8501"

# 6. Open browser and go to: http://localhost:8501
```

#### Solution B: Port Already in Use
```bash
# If port 8501 is busy, use a different port:
streamlit run app.py --server.port 8502

# Then open: http://localhost:8502
```

#### Solution C: Kill Existing Streamlit Processes
```bash
# Find and kill any running streamlit processes
pkill -f streamlit

# Then try running again
streamlit run app.py
```

---

### Issue 2: "App loads but shows error when clicking 'Run Agent Triage'"

**Symptoms:**
- App interface loads fine
- Clicking the button shows an error about LLM

**This is EXPECTED** - The LLM is not configured yet.

**Error you'll see:**
```
❌ Error: LLM Provider NOT provided. Pass in the LLM 
provider you are trying to call...
```

**Quick Fix (5 minutes):**

1. **Get OpenAI API Key:**
   - Go to: https://platform.openai.com/api-keys
   - Sign up / Log in
   - Create new API key
   - Copy it (starts with `sk-...`)

2. **Add to .env file:**
   ```bash
   echo "OPENAI_API_KEY=sk-your-actual-key-here" >> .env
   ```

3. **Update crew.py (lines 26-31):**
   ```python
   # Replace the existing llm initialization with:
   os.environ["OPENAI_API_KEY"] = os.getenv("OPENAI_API_KEY")
   llm = LLM(
       model="gpt-4o-mini",
       temperature=0.7
   )
   ```

4. **Restart the app:**
   - Press `Ctrl+C` in terminal
   - Run `streamlit run app.py` again
   - Try the "Run Agent Triage" button

---

### Issue 3: Import Errors

**Symptoms:**
```
ModuleNotFoundError: No module named 'streamlit'
```

**Solution:**
```bash
cd "/home/saleha-mehmood/Downloads/crew AI agentic assignment"
source venv/bin/activate
pip install streamlit
streamlit run app.py
```

---

### Issue 4: "This page isn't working" / HTTP 500 Error

**Symptoms:**
- Page loads initially
- Then shows "This page isn't working"
- Console shows Python errors

**Solution:**
Check the terminal for Python errors and fix them.

Common fixes:
```bash
# Reinstall dependencies
pip install -r requirements.txt

# Clear Streamlit cache
streamlit cache clear

# Run again
streamlit run app.py
```

---

### Issue 5: Page Loads but Nothing Happens

**Symptoms:**
- App loads
- You enter data
- Click button
- Nothing happens (no error, no result)

**Solution:**
1. Check browser console (F12) for JavaScript errors
2. Check terminal for Python errors
3. Try refreshing the page
4. Clear browser cache
5. Try in incognito mode

---

## 🚀 Step-by-Step Success Path

Follow these steps in order:

### Step 1: Verify Environment
```bash
cd "/home/saleha-mehmood/Downloads/crew AI agentic assignment"
source venv/bin/activate
python --version  # Should show Python 3.8+
```

### Step 2: Check Dependencies
```bash
pip list | grep streamlit  # Should show streamlit
pip list | grep crewai     # Should show crewai
```

### Step 3: Start App
```bash
streamlit run app.py
```

**Look for:**
```
  You can now view your Streamlit app in your browser.
  Local URL: http://localhost:8501
```

### Step 4: Open Browser
- Go to: `http://localhost:8501`
- You should see the app interface

### Step 5: Test Interface (Without LLM)
- App should load with title "Automated Project Health Monitor"
- Sidebar should show "About" and "Quick Test Cases"
- Input fields should be visible
- Button should be clickable

### Step 6: Configure LLM (To Actually Run Analysis)
- Follow "Issue 2" solution above
- Get OpenAI key
- Update .env and crew.py
- Restart app

### Step 7: Test Full Functionality
- Click "Load: Critical Bug" in sidebar
- Click "🚀 Run Agent Triage"
- Should see results with Category, Priority, etc.

---

## 🐛 Debug Commands

### Check if Streamlit is Running
```bash
ps aux | grep streamlit
```

### Check Port Usage
```bash
lsof -i :8501
```

### View Streamlit Logs
```bash
# Logs appear in the terminal where you ran streamlit
# Scroll up to see any errors
```

### Test App Import
```bash
cd "/home/saleha-mehmood/Downloads/crew AI agentic assignment"
source venv/bin/activate
python -c "import app; print('App imports OK')"
```

### Test CrewAI Import
```bash
python -c "from crew import create_issue_triage_crew; print('Crew imports OK')"
```

---

## 💡 Quick Diagnostic

Run this command to check your setup:
```bash
cd "/home/saleha-mehmood/Downloads/crew AI agentic assignment"
source venv/bin/activate

echo "=== Python Version ==="
python --version

echo -e "\n=== Key Packages ==="
pip list | grep -E "streamlit|crewai|python-dotenv"

echo -e "\n=== Environment Variables ==="
if [ -f .env ]; then
    echo ".env file exists"
    grep -c "API_KEY" .env && echo "API keys found in .env"
else
    echo "⚠️  .env file missing"
fi

echo -e "\n=== Files Check ==="
ls -lh app.py crew.py 2>/dev/null | awk '{print $9, $5}'

echo -e "\n=== Try Starting App ==="
echo "Run: streamlit run app.py"
```

---

## 🔍 What's Your Specific Error?

Please share:
1. **What you see in the browser** (screenshot or description)
2. **Terminal output** (any error messages)
3. **What step you're at** (just launched? clicked button? etc.)

### Common Scenarios:

**"Can't connect to localhost:8501"**
→ App isn't running. Follow Step 1-3 above.

**"Page loads, button click shows LLM error"**
→ Expected! Follow Issue 2 solution to configure OpenAI.

**"Import errors in terminal"**
→ Dependencies missing. Run: `pip install -r requirements.txt`

**"App was working, now it's not"**
→ Restart it: `Ctrl+C`, then `streamlit run app.py`

---

## ✅ Success Checklist

- [ ] Terminal shows "You can now view your Streamlit app"
- [ ] Browser opens http://localhost:8501
- [ ] Page shows "Automated Project Health Monitor" title
- [ ] Sidebar visible with quick test buttons
- [ ] Input fields are editable
- [ ] "Run Agent Triage" button is visible

**If all above are checked:** App is working! 

**If you get LLM error when clicking button:** Normal - follow Issue 2 to fix.

---

## 🆘 Still Stuck?

Try the **Nuclear Option** (Fresh Start):

```bash
cd "/home/saleha-mehmood/Downloads/crew AI agentic assignment"

# Kill all streamlit
pkill -f streamlit

# Deactivate and reactivate venv
deactivate
source venv/bin/activate

# Reinstall streamlit
pip install --force-reinstall streamlit

# Clear cache
rm -rf ~/.streamlit/

# Run app
streamlit run app.py --server.port 8502
```

Then open: http://localhost:8502

---

**Need more help?** Tell me exactly what error message you see!

