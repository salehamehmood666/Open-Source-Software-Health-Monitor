"""
Automated Project Health Monitor Playground
Streamlit application for testing the Community Manager Agent's triage and response logic.
"""

import streamlit as st
import json
from datetime import datetime
from crew import create_issue_triage_crew

# ==================== PAGE CONFIGURATION ====================

st.set_page_config(
    page_title="GitHub Issue Triage Playground",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==================== CUSTOM CSS ====================

st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 0.5rem;
    }
    .sub-header {
        font-size: 1.2rem;
        color: #666;
        text-align: center;
        margin-bottom: 2rem;
    }
    .stButton>button {
        width: 100%;
        background-color: #1f77b4;
        color: white;
        font-size: 1.1rem;
        font-weight: bold;
        padding: 0.75rem;
        border-radius: 8px;
        border: none;
    }
    .stButton>button:hover {
        background-color: #1557a0;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 8px;
        margin: 0.5rem 0;
    }
    .success-box {
        background-color: #d4edda;
        border-left: 4px solid #28a745;
        padding: 1rem;
        border-radius: 4px;
        margin: 1rem 0;
    }
    .error-box {
        background-color: #f8d7da;
        border-left: 4px solid #dc3545;
        padding: 1rem;
        border-radius: 4px;
        margin: 1rem 0;
    }
    .info-box {
        background-color: #d1ecf1;
        border-left: 4px solid #17a2b8;
        padding: 1rem;
        border-radius: 4px;
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)

# ==================== HEADER ====================

st.markdown('<div class="main-header">🤖 Automated Project Health Monitor</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-header">Test the Community Manager Agent\'s Triage and Response Logic</div>', unsafe_allow_html=True)

st.markdown("---")

# ==================== SIDEBAR ====================

with st.sidebar:
    st.header("ℹ️ About")
    st.markdown("""
    This playground allows you to test the **Community Manager Agent** - an AI-powered system that:
    
    - 📋 Categorizes GitHub issues
    - 🎯 Assigns priority levels
    - 💬 Drafts professional responses
    - 🏷️ Suggests appropriate labels
    
    ### How to Use:
    1. Enter an issue title
    2. Describe the issue
    3. Click "Run Agent Triage"
    4. Review the AI analysis
    
    ### Agent Categories:
    - 🐛 **Bug** - Broken functionality
    - ✨ **Feature Request** - New capabilities
    - 📚 **Documentation** - Docs updates
    - ❓ **Question** - User inquiries
    - 📦 **Other** - Miscellaneous
    
    ### Priority Levels:
    - 🔴 **Critical** - Urgent, blocking
    - 🟠 **High** - Important, significant impact
    - 🟡 **Medium** - Moderate priority
    - 🟢 **Low** - Nice-to-have, minor
    """)
    
    st.markdown("---")
    
    st.header("🧪 Quick Test Cases")
    
    if st.button("Load: Critical Bug", use_container_width=True):
        st.session_state['test_title'] = "Critical: Application crashes on save settings button"
        st.session_state['test_body'] = "The entire application closes unexpectedly when I click save. This happens every time on Windows 11. I lost all my work."
        st.rerun()
    
    if st.button("Load: Feature Request", use_container_width=True):
        st.session_state['test_title'] = "Suggestion: Add dark mode theme option"
        st.session_state['test_body'] = "The application looks great, but an option for a dark mode would be easier on the eyes, especially late at night. No rush, just a suggestion."
        st.rerun()
    
    if st.button("Load: Documentation Issue", use_container_width=True):
        st.session_state['test_title'] = "Installation instructions are unclear"
        st.session_state['test_body'] = "The README.md file doesn't clearly explain how to install dependencies. The current instructions say 'pip install requirements.txt' which is incorrect. It should be 'pip install -r requirements.txt'."
        st.rerun()

# ==================== MAIN CONTENT ====================

# Initialize session state
if 'test_title' not in st.session_state:
    st.session_state['test_title'] = ""
if 'test_body' not in st.session_state:
    st.session_state['test_body'] = ""

# Create two columns for better layout
col1, col2 = st.columns([1, 1])

with col1:
    st.header("📝 Issue Input")
    st.markdown("Enter the GitHub issue details below:")
    
    # Issue Title Input
    issue_title = st.text_input(
        "Issue Title",
        value=st.session_state['test_title'],
        placeholder="e.g., Application crashes when clicking save button",
        help="Enter a descriptive title for the issue",
        key="title_input"
    )
    
    # Issue Body Input
    issue_body = st.text_area(
        "Issue Description",
        value=st.session_state['test_body'],
        placeholder="Describe the issue in detail...\n\nInclude:\n- Steps to reproduce\n- Expected behavior\n- Actual behavior\n- Environment details",
        height=300,
        help="Provide detailed information about the issue",
        key="body_input"
    )
    
    # Metadata inputs (optional)
    with st.expander("⚙️ Advanced Options (Optional)"):
        issue_number = st.number_input(
            "Issue Number",
            min_value=1,
            value=999,
            help="Simulated GitHub issue number"
        )
        
        issue_author = st.text_input(
            "Author Username",
            value="test_user",
            help="Username of the issue reporter"
        )

with col2:
    st.header("🤖 Agent Analysis")
    
    # Run Agent Button
    run_button = st.button(
        "🚀 Run Agent Triage",
        type="primary",
        use_container_width=True,
        help="Execute the Community Manager Agent to analyze this issue"
    )
    
    # Placeholder for results
    results_container = st.container()

# ==================== AGENT EXECUTION ====================

if run_button:
    if not issue_title.strip() or not issue_body.strip():
        with results_container:
            st.markdown('<div class="error-box">⚠️ <strong>Error:</strong> Please provide both a title and description for the issue.</div>', unsafe_allow_html=True)
    else:
        with results_container:
            # Show loading state
            with st.spinner("🤖 Community Manager Agent is analyzing the issue..."):
                try:
                    # Prepare the issue payload
                    issue_payload = {
                        "type": "issue",
                        "number": int(issue_number),
                        "title": issue_title,
                        "body": issue_body,
                        "author": issue_author,
                        "labels": [],
                        "created_at": datetime.now().isoformat() + "Z"
                    }
                    
                    # Create and run the crew
                    crew = create_issue_triage_crew(issue_payload)
                    result = crew.kickoff()
                    
                    # Success message
                    st.markdown('<div class="success-box">✅ <strong>Analysis Complete!</strong> The Community Manager Agent has finished processing your issue.</div>', unsafe_allow_html=True)
                    
                    # Parse the result
                    # The result should be a JSON string or structured object
                    result_str = str(result)
                    
                    # Try to parse as JSON
                    try:
                        if isinstance(result, str):
                            # Try to extract JSON from the string
                            import re
                            json_match = re.search(r'\{[^{}]*"issue_number"[^{}]*\}', result_str, re.DOTALL)
                            if json_match:
                                result_json = json.loads(json_match.group())
                            else:
                                result_json = None
                        else:
                            result_json = None
                        
                        if result_json:
                            # Display structured results
                            st.markdown("### 📊 Triage Results")
                            
                            # Create metrics row
                            metric_col1, metric_col2, metric_col3 = st.columns(3)
                            
                            with metric_col1:
                                category = result_json.get("category", "Unknown")
                                category_emoji = {
                                    "Bug": "🐛",
                                    "Feature Request": "✨",
                                    "Documentation": "📚",
                                    "Question": "❓",
                                    "Other": "📦"
                                }.get(category, "📋")
                                st.metric("Category", f"{category_emoji} {category}")
                            
                            with metric_col2:
                                priority = result_json.get("priority", "Unknown")
                                priority_emoji = {
                                    "Critical": "🔴",
                                    "High": "🟠",
                                    "Medium": "🟡",
                                    "Low": "🟢"
                                }.get(priority, "⚪")
                                st.metric("Priority", f"{priority_emoji} {priority}")
                            
                            with metric_col3:
                                labels_count = len(result_json.get("suggested_labels", []))
                                st.metric("Suggested Labels", f"🏷️ {labels_count}")
                            
                            # Display labels
                            if "suggested_labels" in result_json and result_json["suggested_labels"]:
                                st.markdown("#### 🏷️ Suggested Labels")
                                label_html = " ".join([
                                    f'<span style="background-color: #0366d6; color: white; padding: 4px 8px; border-radius: 12px; margin: 2px; display: inline-block;">{label}</span>'
                                    for label in result_json["suggested_labels"]
                                ])
                                st.markdown(label_html, unsafe_allow_html=True)
                            
                            # Display draft response
                            if "draft_response" in result_json:
                                st.markdown("#### 💬 Draft Response")
                                st.info(result_json["draft_response"])
                            
                            # Display reasoning
                            if "reasoning" in result_json:
                                with st.expander("🧠 Agent Reasoning", expanded=False):
                                    st.markdown(result_json["reasoning"])
                            
                            # Display full JSON
                            with st.expander("📄 Full JSON Output", expanded=False):
                                st.json(result_json)
                        
                        else:
                            # Fallback: display raw result
                            st.markdown("### 📄 Agent Output")
                            st.markdown('<div class="info-box">The agent produced the following analysis:</div>', unsafe_allow_html=True)
                            st.text_area("Raw Output", result_str, height=400)
                    
                    except Exception as parse_error:
                        # If JSON parsing fails, show raw output
                        st.markdown("### 📄 Agent Output")
                        st.markdown('<div class="info-box">The agent produced the following analysis:</div>', unsafe_allow_html=True)
                        st.text_area("Raw Output", result_str, height=400)
                        st.caption(f"Note: Could not parse as structured JSON. Error: {str(parse_error)}")
                
                except Exception as e:
                    # Error handling
                    error_message = str(e)
                    st.markdown(f'<div class="error-box">❌ <strong>Error:</strong> {error_message}</div>', unsafe_allow_html=True)
                    
                    # Provide helpful troubleshooting
                    st.markdown("### 🔧 Troubleshooting")
                    
                    if "LLM" in error_message or "API" in error_message or "key" in error_message.lower():
                        st.markdown("""
                        **LLM Configuration Issue Detected**
                        
                        The system is having trouble connecting to the AI model. Please ensure:
                        
                        1. ✅ Your API key is set in the `.env` file
                        2. ✅ The API key is valid and has credits
                        3. ✅ The correct model provider is configured in `crew.py`
                        
                        **Quick Fix Options:**
                        - Use OpenAI: Set `OPENAI_API_KEY` in `.env` and update `crew.py` to use `gpt-4o-mini`
                        - Use Anthropic: Set `ANTHROPIC_API_KEY` and use `claude-3-haiku-20240307`
                        
                        See `SETUP_NOTES.md` for detailed instructions.
                        """)
                    else:
                        st.error(f"Error details: {error_message}")
                    
                    # Show error details in expander
                    with st.expander("🐛 Technical Error Details"):
                        st.code(error_message)

# ==================== FOOTER ====================

st.markdown("---")

footer_col1, footer_col2, footer_col3 = st.columns(3)

with footer_col1:
    st.markdown("### 📚 Documentation")
    st.markdown("""
    - [README.md](README.md)
    - [SETUP_NOTES.md](SETUP_NOTES.md)
    - [VERIFICATION_SUMMARY.md](VERIFICATION_SUMMARY.md)
    """)

with footer_col2:
    st.markdown("### 🛠️ System Status")
    st.markdown("""
    - ✅ Agents: Loaded
    - ✅ Tasks: Configured
    - ✅ UI: Active
    - ⚠️ LLM: Check Config
    """)

with footer_col3:
    st.markdown("### 🎯 Quick Links")
    st.markdown("""
    - [CrewAI Docs](https://docs.crewai.com/)
    - [GitHub API](https://docs.github.com/en/rest)
    - [Streamlit](https://streamlit.io/)
    """)

st.markdown("---")
st.caption("🤖 Powered by CrewAI | Built with Streamlit | AI-Driven GitHub Repository Maintenance")

