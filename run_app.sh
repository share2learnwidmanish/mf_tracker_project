#!/bin/bash
# ============================================================================
# Mutual Fund Portfolio Analyzer - Mac/Linux Startup Script
# ============================================================================
# This shell script makes it easy to run the app on Mac/Linux
#
# Usage: bash run_app.sh (or chmod +x run_app.sh && ./run_app.sh)
# ============================================================================

echo ""
echo "============================================================================"
echo "   | Mutual Fund Portfolio Analyzer"
echo "   | Loading..."
echo "============================================================================"
echo ""

# Check if virtual environment exists
if [ ! -d ".venv" ]; then
    echo "ERROR: Virtual environment not found!"
    echo ""
    echo "Please run quickstart.py first:"
    echo "   python quickstart.py"
    echo ""
    exit 1
fi

# Activate virtual environment
source .venv/bin/activate

# Check if streamlit is installed
python -c "import streamlit" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "ERROR: Streamlit not installed!"
    echo ""
    echo "Installing dependencies..."
    pip install -r requirements.txt
fi

# Run the app
echo ""
echo "============================================================================"
echo "   Starting Streamlit application..."
echo "   "
echo "   App URL: http://localhost:8501"
echo "   "
echo "   Press Ctrl+C to stop the app"
echo "============================================================================"
echo ""

python -m streamlit run app.py

# Check for errors
if [ $? -ne 0 ]; then
    echo ""
    echo "ERROR: App failed to start"
    echo "Check error messages above"
fi
