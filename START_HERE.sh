#!/bin/bash

# Clear and easy script to start the Streamlit app

clear
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "  🤖 STREAMLIT APP LAUNCHER"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""

# Go to the right directory
cd "/home/saleha-mehmood/Downloads/crew AI agentic assignment"

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "❌ ERROR: Virtual environment not found!"
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "✅ Step 1/4: Activating virtual environment..."
source venv/bin/activate

# Install streamlit if not installed
if ! python -c "import streamlit" 2>/dev/null; then
    echo "📦 Installing Streamlit..."
    pip install streamlit -q
fi

# Kill any existing streamlit processes
echo "✅ Step 2/4: Stopping any old instances..."
pkill -f "streamlit run" 2>/dev/null

# Wait a moment
sleep 2

# Start the app
echo "✅ Step 3/4: Starting Streamlit app..."
echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "  ⚠️  IMPORTANT: KEEP THIS WINDOW OPEN!"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "✅ Step 4/4: Launching..."
echo ""
echo "🌐 Once you see 'Local URL: http://localhost:8501' below,"
echo "   open your browser and go to: http://localhost:8501"
echo ""
echo "🛑 To STOP the app: Press Ctrl+C"
echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""

# Run streamlit
streamlit run app.py --server.headless false

