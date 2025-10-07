#!/bin/bash

# Simple launcher script for the Streamlit app

echo "🚀 Starting Automated Project Health Monitor..."
echo ""

# Change to the correct directory
cd "/home/saleha-mehmood/Downloads/crew AI agentic assignment"

# Check if venv exists
if [ ! -d "venv" ]; then
    echo "❌ Error: Virtual environment not found!"
    echo "Please run: python3 -m venv venv"
    exit 1
fi

# Activate virtual environment
echo "✅ Activating virtual environment..."
source venv/bin/activate

# Check if streamlit is installed
if ! python -c "import streamlit" 2>/dev/null; then
    echo "❌ Error: Streamlit not installed!"
    echo "Installing streamlit..."
    pip install streamlit
fi

# Check if app.py exists
if [ ! -f "app.py" ]; then
    echo "❌ Error: app.py not found!"
    exit 1
fi

echo "✅ Environment ready!"
echo ""
echo "📱 Starting Streamlit app..."
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "🌐 The app will open in your browser at:"
echo "   http://localhost:8501"
echo ""
echo "⚠️  Note: If you see an LLM error when clicking the button,"
echo "   that's normal - you need to configure an API key first."
echo "   See TROUBLESHOOTING.md for details."
echo ""
echo "🛑 To stop the app: Press Ctrl+C"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""

# Run the app
streamlit run app.py

