"""
===============================================================================
Configuration Guide - MF Portfolio Analyzer
===============================================================================
Detailed guide for configuring the application for your needs
===============================================================================
"""

# ============================================================================
# 1. ENVIRONMENT SETUP
# ============================================================================

"""
OPTION A: Using Quick Start Script (Recommended)
================================================

1. Open PowerShell in the project folder
2. Run: python quickstart.py
3. Follow the prompts
4. Script will:
   - Check Python version
   - Create virtual environment
   - Install all dependencies
   - Help configure API key
   - Start the app


OPTION B: Manual Setup (Step by Step)
======================================

1. Create Virtual Environment:
   python -m venv .venv

2. Activate Virtual Environment (Windows):
   .venv\Scripts\Activate.ps1
   
   OR (if execution policy error):
   Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
   .venv\Scripts\Activate.ps1

3. Upgrade Pip:
   python -m pip install --upgrade pip

4. Install Requirements:
   pip install -r requirements.txt

5. Verify Installation:
   pip list

6. Run Application:
   streamlit run app.py
"""

# ============================================================================
# 2. LLM CONFIGURATION
# ============================================================================

"""
TWO WAYS TO CONFIGURE LLM:

METHOD 1: OpenAI (Default) - Recommended for Beginners
========================================================

1. Get API Key:
   - Visit: https://platform.openai.com
   - Sign up or login
   - Go to: API keys section
   - Create new API key
   - Copy the key

2. Add to App:
   - Run: streamlit run app.py
   - In browser, go to sidebar (top-left)
   - Click: ⚙️ Configuration
   - Expand: 🤖 LLM Settings
   - Leave "Use Custom LLM" unchecked
   - Paste your API key
   - Click: "Test OpenAI Connection"

3. Cost Tracking:
   - Check usage: https://platform.openai.com/usage
   - Set spending limits: https://platform.openai.com/account/billing/limits
   - Models used: gpt-3.5-turbo (most affordable)

4. Pricing Examples:
   - 1000 tokens (typical analysis): ~$0.001
   - 100 analyses: ~$0.10


METHOD 2: Custom LLM API
=========================

If you have your own LLM API (e.g., local Ollama, custom service):

1. In App Sidebar:
   - ⚙️ Configuration > 🤖 LLM Settings
   - Check: "Use Custom LLM (API)"
   
2. Enter Details:
   - API Base URL: e.g., http://localhost:8000/v1
                   or https://api.yourservice.com/v1
   - API Key: Your authentication token
   
3. Format Requirements:
   - Must be compatible with OpenAI API format
   - Should accept: /chat/completions endpoint
   - Headers: {"Authorization": "Bearer YOUR_KEY"}
   
4. Test Connection:
   - Click: "Test Connection" button
   - If successful: ✅ Green message
   - If failed: ❌ Check logs and fix

5. Local Ollama Example:
   - Install Ollama: https://ollama.ai
   - Run: ollama serve
   - URL: http://localhost:11434/v1
   - API Key: Not needed (can use any value)
"""

# ============================================================================
# 3. DATA FILE FORMAT
# ============================================================================

"""
EXCEL FILE REQUIREMENTS:
========================

Column Names (Case-Sensitive):
- "Fund Name"         - Name of mutual fund (text)
- "Invested Value"    - Amount invested in ₹ (number)
- "Current Value"     - Current market value in ₹ (number)
- "Month"             - Investment date (date format)

Example Data:
┌─────────────────────────┬────────────────┬──────────────┬──────────┐
│ Fund Name               │ Invested Value │ Current Value│ Month    │
├─────────────────────────┼────────────────┼──────────────┼──────────┤
│ HDFC Growth             │ 50000          │ 55000        │ 2025-01  │
│ ICICI Prudential        │ 30000          │ 32000        │ 2025-02  │
│ Axis Bluechip Fund      │ 25000          │ 27000        │ 2024-12  │
│ Nifty Index Fund        │ 20000          │ 21500        │ 2025-02  │
│ HDFC Balanced Advantage │ 40000          │ 42000        │ 2025-01  │
└─────────────────────────┴────────────────┴──────────────┴──────────┘

Date Formats Accepted:
- 2025-01 (YYYY-MM)
- 2025-01-15 (YYYY-MM-DD)
- 01/15/2025 (MM/DD/YYYY)
- 2025 January 15

Important Rules:
✓ No currency symbols (just numbers)
✓ No commas in numbers (use 50000 not 50,000)
✓ All values must be positive numbers
✓ No empty rows or columns
✓ Column headers must match exactly
✓ Save as .xlsx or .xls format

Validation:
The app will:
- Check for required columns
- Validate numeric data
- Ensure dates are valid
- Show error messages if issues found
"""

# ============================================================================
# 4. FUND CATEGORY DETECTION
# ============================================================================

"""
AUTOMATIC CATEGORY DETECTION:
=============================

The app automatically categorizes funds based on their names:

Category             | Keywords Detected
─────────────────────┼──────────────────────────────
Large Cap           | "large", "bluechip"
Mid Cap             | "mid", "midcap"
Small Cap           | "small", "smallcap"
Hybrid              | "hybrid", "balanced", "conservative"
Debt                | "debt", "bond", "fixed", "income"
Liquid              | "liquid", "money market", "overnight"
Gold                | "gold", "precious metal"
International       | "international", "global", "us", "japan"
Index               | "index", "nifty", "sensex"
Dividend            | "dividend", "yield"
Equity Growth       | Default if no keywords match

CUSTOMIZE CATEGORIES:
====================

Edit: modules/utils.py
Function: extract_category_from_fund_name()

Example:
    category_keywords = {
        "Large Cap": ["large", "bluechip", "hdfc"],
        "Mid Cap": ["mid", "midcap"],
        "SmallCap": ["small", "smallcap"],  # Add custom name
        "My Custom": ["custom", "keyword"],  # Add custom category
    }

Then:
- Fund with "custom" in name → "My Custom" category
- Fund with "hdfc" in name → "Large Cap" category
"""

# ============================================================================
# 5. CUSTOMIZING VISUALIZATIONS
# ============================================================================

"""
MODIFY CHARTS:
==============

All visualizations in: modules/visualizations.py

Available Functions:
- create_category_chart()    - Investment by category
- create_returns_chart()     - Invested vs current value
- create_allocation_pie()    - Pie chart allocation
- create_risk_chart()        - Risk-return scatter
- create_monthly_trend()     - Trend over time

To Change Colors:
    fig.update_traces(marker_color='red')

To Change Height:
    fig.update_layout(height=500)

To Change Title:
    fig.update_layout(title="My Custom Title")

To Add New Chart:
    1. Create new function in visualizations.py
    2. Use plotly.express or plotly.graph_objects
    3. Call it from app.py
    4. Display with: st.plotly_chart(fig)

Example:
    def create_custom_chart(data):
        fig = px.histogram(data, x='Fund Name', y='Return %')
        return fig
"""

# ============================================================================
# 6. MODIFYING AI ANALYSIS PROMPT
# ============================================================================

"""
CHANGE LLM ANALYSIS PROMPT:
===========================

File: modules/llm_handler.py
Function: prepare_analysis_prompt()

Current Default:
    Analyzes portfolio for:
    - Diversification
    - Risk assessment
    - Recommendations
    - Expected returns

CUSTOMIZE:
----------

1. Simple Edit - Change Instructions:
    prompt = f\"\"\"
    Analyze this MF portfolio:
    {portfolio_summary}
    
    ONLY focus on:
    - Top 3 investment recommendations
    - Risk factors
    \"\"\"

2. Add Custom Analysis:
    prompt = f\"\"\"
    {portfolio_summary}
    
    Also provide:
    - Tax implications
    - Rebalancing suggestions
    - Comparison with benchmark indices
    \"\"\"

3. Change Tone:
    - Academic: "Provide technical analysis..."
    - Casual: "Tell me about my portfolio like I'm a beginner..."
    - Conservative: "Focus on capital preservation and risk..."
"""

# ============================================================================
# 7. TROUBLESHOOTING
# ============================================================================

"""
COMMON ISSUES & SOLUTIONS:
==========================

Problem: "No module named 'streamlit'"
Solution:
  1. Check virtual environment is activated
  2. Run: .venv\Scripts\Activate.ps1
  3. Install: pip install streamlit

Problem: "API key invalid"
Solution:
  1. Copy key again from platform.openai.com
  2. Remove extra spaces
  3. Make sure it's the latest key (old ones expire)
  4. Check account has API credits

Problem: "Port 8501 already in use"
Solution:
  streamlit run app.py --server.port 8502

Problem: "Excel file shows error"
Solution:
  1. Check column names match exactly
  2. Remove empty rows
  3. Ensure numbers don't have commas
  4. Verify date format (YYYY-MM or YYYY-MM-DD)
  5. Save as .xlsx

Problem: "AI Analysis fails"
Solution:
  1. Test API connection first
  2. Check internet connection
  3. Verify API key is valid
  4. Check OpenAI account has credits
  5. Try with less data first

Problem: "App freezes/hangs"
Solution:
  1. Stop app (Ctrl+C)
  2. Clear browser cache
  3. Run: pip install --upgrade streamlit
  4. Restart: streamlit run app.py

Problem: "Charts not displaying"
Solution:
  1. Refresh browser (F5)
  2. Check data has valid numbers
  3. Ensure no empty cells
  4. Try different browser
"""

# ============================================================================
# 8. PERFORMANCE TIPS
# ============================================================================

"""
OPTIMIZE APPLICATION:
=====================

For Better Performance:

1. Data Size:
   - App works best with 5-20 funds
   - Can handle up to 100+ funds
   - Very large files may load slowly

2. API Calls:
   - Each analysis uses ~500 tokens (~$0.0005)
   - Limit analysis requests to save cost
   - Cache results when possible

3. Visualization:
   - Interactive charts may lag with 50+ funds
   - Consider filtering data if slow

4. Memory:
   - App uses ~100-200 MB RAM
   - Fine for modern computers
   - Close other apps if using old computer
"""

# ============================================================================
# 9. BACKUP & EXPORT
# ============================================================================

"""
PROTECTING YOUR DATA:
====================

Backup Strategy:
1. Keep original Excel files
2. Export results regularly
3. Document API key location (securely)
4. Note your fund categories for migration

Export Options:
- Excel (.xlsx)
- CSV (.csv)
- Both preserve all calculations

To Recover:
1. Original data: Use saved Excel files
2. Analysis: Re-run the analysis
3. Settings: Reconfigure in sidebar
"""

# ============================================================================
# 10. SUPPORT & RESOURCES
# ============================================================================

"""
HELPFUL RESOURCES:
==================

Streamlit:
  - Official: https://streamlit.io
  - Docs: https://docs.streamlit.io
  - Gallery: https://streamlit.io/gallery

Pandas:
  - Docs: https://pandas.pydata.org
  - Cheat Sheet: https://pandas.pydata.org/Pandas_Cheat_Sheet.pdf

Plotly:
  - Docs: https://plotly.com/python
  - Examples: https://plotly.com/python/plotly-express

OpenAI:
  - Platform: https://platform.openai.com
  - API Docs: https://platform.openai.com/docs
  - Pricing: https://openai.com/pricing

Python:
  - Official: https://python.org
  - Tutorial: https://docs.python.org/3/tutorial

Mutual Fund Info (India):
  - AMFI: https://www.amfiindia.com
  - SEBI: https://www.sebi.gov.in
  - NSE: https://www.nseindia.com

Issues or Questions:
  - Check code comments (well-documented)
  - Review error messages
  - Check SETUP_GUIDE.md
"""

print(__doc__)
