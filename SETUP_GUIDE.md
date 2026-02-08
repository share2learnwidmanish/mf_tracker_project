# Mutual Fund Portfolio Analyzer - Setup Guide

## 📋 Quick Overview

A Streamlit-based tool to analyze mutual fund investments with AI-powered insights. Built for simplicity and ease of use on Windows machines.

**Stack:** Python, Streamlit, Pandas, Plotly, OpenAI API

---

## 🎯 Step-by-Step Setup (Windows)

### **Step 1: Verify Python Installation**

Open PowerShell and verify Python is installed:

```powershell
python --version
```

Required: Python 3.8 or higher. If not installed, download from [python.org](https://www.python.org)

---

### **Step 2: Navigate to Project Directory**

```powershell
cd c:\Users\maniagar\mf_analyzer
```

---

### **Step 3: Create Virtual Environment**

Create an isolated Python environment for this project:

```powershell
python -m venv .venv
```

Activate the virtual environment:

```powershell
.venv\Scripts\Activate.ps1
```

**Note:** If you get an execution policy error, run:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

---

### **Step 4: Install Dependencies**

Install all required packages:

```powershell
pip install -r requirements.txt
```

This will install:
- **streamlit** - Web framework
- **pandas** - Data manipulation
- **plotly** - Interactive charts
- **openpyxl** - Excel file handling
- **requests** - API calls for LLM

Verify installation:
```powershell
pip list
```

---

### **Step 5: Get LLM API Key**

You have two options:

#### **Option A: Use OpenAI (Recommended for beginners)**

1. Go to [platform.openai.com](https://platform.openai.com)
2. Sign up or log in
3. Navigate to "API Keys" section
4. Create a new API key
5. Copy the key (keep it safe - don't share!)
6. Save it for later use in the app

**Cost:** OpenAI charges per API call. Check pricing at https://openai.com/pricing

#### **Option B: Use Custom LLM API**

If you have a custom LLM API:
- Get the API endpoint URL
- Get your API key
- You'll enter these in the app's sidebar

---

### **Step 6: Run the Application**

```powershell
streamlit run app.py
```

The app will open in your default browser at `http://localhost:8501`

---

## 📊 Using the Application

### **1. Configure LLM (Sidebar)**

- Click the ⚙️ Configuration menu
- Expand "🤖 LLM Settings"
- Choose: Use OpenAI (default) or Custom LLM
- Enter your API key
- Click "Test Connection" to verify

### **2. Upload Data (Main Page)**

- Click "📁 Upload Your Portfolio Data"
- Select your Excel file
- File must have columns:
  - **Fund Name** - Name of the fund
  - **Invested Value** - Amount you invested (₹)
  - **Current Value** - Current market value (₹)
  - **Month** - Date of investment (YYYY-MM format)

**Example Excel Format:**
| Fund Name | Invested Value | Current Value | Month |
|-----------|---|---|---|
| HDFC Growth | 50000 | 55000 | 2025-01 |
| ICICI Prudential | 30000 | 32000 | 2025-02 |

### **3. View Dashboard**

After upload, you'll see:
- **Portfolio Summary** - Total invested, current value, returns
- **Charts** - Category distribution and fund-wise returns
- **Detailed Table** - Fund-by-fund breakdown
- **AI Analysis** - LLM insights and recommendations

### **4. Get AI Analysis**

- Ensure LLM is configured
- Click "🔮 Generate AI Analysis"
- App will send your portfolio to the LLM
- Get insights on:
  - Diversification
  - Risk assessment
  - Expected returns (next 1 year)
  - Recommendations

### **5. Export Results**

- Click "💾 Download as Excel" or "📄 Download as CSV"
- Save your analysis locally

---

## 🔧 Configuration Files

### **app.py**
Main application file. Contains:
- UI layout and configuration
- Data upload handling
- Visualization display
- LLM integration

### **modules/data_loader.py**
Handles Excel file reading and validation

### **modules/llm_handler.py**
Manages LLM API connections (OpenAI and custom)

### **modules/visualizations.py**
Creates interactive charts using Plotly

### **modules/utils.py**
Helper functions:
- Fund category detection
- Return calculations
- Risk rating
- Recommendations

---

## 📝 Example Excel File Format

Create an Excel file with this structure:

```
Fund Name              | Invested Value | Current Value | Month
HDFC Growth            | 50000          | 55000         | 2025-01
ICICI Prudential       | 30000          | 32000         | 2025-02
Axis Bluechip          | 25000          | 27000         | 2024-12
Nifty Index Fund       | 20000          | 21500         | 2025-02
HDFC Balanced          | 40000          | 42000         | 2025-01
```

**Important:**
- Use numeric values (no currency symbols)
- Use dates in YYYY-MM or YYYY-MM-DD format
- No empty rows or columns
- Column names must match exactly

---

## 🐛 Troubleshooting

### **Problem: "No module named 'streamlit'"**
**Solution:** Virtual environment not activated. Run:
```powershell
.venv\Scripts\Activate.ps1
```

### **Problem: "Excel file not found"**
**Solution:** Make sure your Excel file is in a known location, and use the upload button in the app

### **Problem: "API key invalid"**
**Solution:** 
- Verify you copied the key correctly (no extra spaces)
- Check your API key hasn't expired
- Ensure you're using the correct API endpoint

### **Problem: "Streamlit not responding"**
**Solution:** 
- Close the browser tab
- Stop the app (Ctrl+C in PowerShell)
- Run `streamlit run app.py` again

### **Problem: "Port 8501 already in use"**
**Solution:** Run on a different port:
```powershell
streamlit run app.py --server.port 8502
```

---

## 💾 Saving Your Work

The app doesn't save data persistently. To keep your analysis:

1. **Export results** - Use the download buttons in the app
2. **Keep original Excel** - Save your data file separately
3. **Document insights** - Copy AI analysis to a text file

---

## 🚀 Advanced Features (Optional)

### **Modify Fund Categories**
Edit `modules/utils.py`, function `extract_category_from_fund_name()`:
```python
category_keywords = {
    "Large Cap": ["large", "bluechip"],
    # Add your custom categories here
}
```

### **Add Custom Analysis**
Add new analysis functions in `modules/llm_handler.py`

### **Change Visualizations**
Edit `modules/visualizations.py` to customize charts

---

## 📚 Code Comments & Documentation

All code files contain:
- **File headers** - Overview of module purpose
- **Function docstrings** - What each function does
- **Inline comments** - Explanation of complex logic
- **Parameter descriptions** - What inputs each function accepts

This makes it easy to understand and modify the code!

---

## 🎓 Learning Resources

### **Streamlit**
- Official Docs: https://docs.streamlit.io
- Tutorial: https://docs.streamlit.io/library/get-started

### **Pandas**
- Documentation: https://pandas.pydata.org/docs
- Cheat Sheet: https://pandas.pydata.org/Pandas_Cheat_Sheet.pdf

### **Plotly**
- Documentation: https://plotly.com/python
- Examples: https://plotly.com/python/plotly-express

### **OpenAI API**
- Documentation: https://platform.openai.com/docs
- API Reference: https://platform.openai.com/docs/api-reference

---

## 🔐 Security Notes

1. **API Keys** - Never commit API keys to version control
2. **Sensitive Data** - Don't share portfolio files with sensitive data
3. **HTTPS Only** - Always use HTTPS for API calls
4. **Token Usage** - Monitor your OpenAI token usage to avoid unexpected bills

---

## 📊 Next Steps

1. **Test the app** - Upload sample data and explore features
2. **Customize** - Modify fund categories and analysis prompts
3. **Integrate** - Connect to your actual portfolio data
4. **Extend** - Add more visualizations or analysis features

---

## 🤝 Support & Issues

If you encounter issues:

1. Check the **Troubleshooting** section above
2. Review code comments for context
3. Check error messages in the browser console
4. Verify all dependencies are installed: `pip list`

---

## 📄 License & Disclaimer

This tool is for **educational and informational purposes only**. It is NOT investment advice.

**Disclaimer:** The tool analyzes historical data and provides insights based on LLM analysis. Past performance does not guarantee future results. Always consult with a financial advisor before making investment decisions.

---

## 🎉 Enjoy!

You now have a powerful Mutual Fund Portfolio Analyzer! Start by uploading your portfolio data and explore the insights. Happy analyzing!
