# 🔍 Simple Diagnostic Test

## Please Run These Commands ONE AT A TIME:

### Command 1: Check if you're in the right directory
```bash
pwd
```
**Expected output:** Should show: `/home/saleha-mehmood/Downloads/crew AI agentic assignment` or similar

**Your output:** _______________

---

### Command 2: Check if files exist
```bash
ls -la app.py crew.py venv
```
**Expected output:** Should list these files

**Your output:** _______________

---

### Command 3: Activate virtual environment
```bash
source venv/bin/activate
```
**Expected output:** Your prompt should change to show `(venv)` at the start

**Your output:** _______________

---

### Command 4: Check if Streamlit is installed
```bash
pip show streamlit | grep Version
```
**Expected output:** Should show `Version: 1.50.0` or similar

**Your output:** _______________

---

### Command 5: Try to start the app
```bash
streamlit run app.py --server.headless true
```

**Leave this running for 10 seconds, then press Ctrl+C**

**Your output:** _______________

---

## What Did You See?

For Command 5, did you see:
- [ ] "You can now view your Streamlit app in your browser"
- [ ] "Local URL: http://localhost:8501"
- [ ] An error message (if yes, copy it below)
- [ ] Nothing happened
- [ ] Something else

**Copy the error here if you saw one:**
_______________

---

## If Command 5 Worked:

1. Open your web browser
2. Type in the address bar: `localhost:8501`
3. Press Enter

**What do you see in the browser?**
- [ ] Loading spinner, then the app interface
- [ ] "This site can't be reached"
- [ ] Blank page
- [ ] Error message (copy it below)

_______________

---

## Browser Screenshot/Description

Please describe EXACTLY what you see in the browser:
_______________

