# 📊 Mutual Fund Portfolio Analyzer

A simple, elegant Streamlit application to analyze your mutual fund investments with AI-powered insights.

## ✨ Features

- 📁 **Excel Data Import** - Upload your MF portfolio data easily
- 📈 **Interactive Visualizations** - Beautiful charts showing portfolio distribution and returns
- 🤖 **AI Analysis** - Get insights powered by OpenAI or your custom LLM
- 📊 **Portfolio Metrics** - View detailed metrics and calculations
- 💾 **Export Options** - Download analysis as Excel or CSV
- 🎨 **User-Friendly UI** - Simple and intuitive interface

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- Windows/Mac/Linux
- OpenAI API key (or custom LLM API)

### Installation

1. **Clone or download this repository**
   ```bash
   cd c:\Users\maniagar\mf_analyzer
   ```

2. **Create virtual environment**
   ```bash
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the app**
   ```bash
   streamlit run app.py
   ```

The app will open in your browser at `http://localhost:8501`

## 📝 Data Format

Upload an Excel file with these columns:
- **Fund Name** - Name of the mutual fund
- **Invested Value** - Amount invested (in ₹)
- **Current Value** - Current market value (in ₹)
- **Month** - Date of investment (YYYY-MM format)

Example:
```
Fund Name                | Invested Value | Current Value | Month
HDFC Growth              | 50000          | 55000         | 2025-01
ICICI Prudential Bluechip| 30000          | 32000         | 2025-02
```

## 🔧 Configuration

### LLM Setup

1. **OpenAI (Default)**
   - Get API key from https://platform.openai.com
   - Enter in the app's LLM settings

2. **Custom LLM**
   - Provide API URL and key
   - Supports any OpenAI-compatible API

## 📊 Available Analysis

- Portfolio allocation by category
- Fund-wise return percentages
- Current vs invested values
- AI-powered insights and recommendations
- Expected returns (next 1 year)

## 🏗️ Project Structure

```
mf_analyzer/
├── app.py                 # Main Streamlit application
├── modules/
│   ├── data_loader.py    # Excel data handling
│   ├── llm_handler.py    # LLM API integration
│   ├── visualizations.py # Chart creation
│   └── utils.py          # Helper functions
├── requirements.txt       # Python dependencies
├── SETUP_GUIDE.md        # Detailed setup instructions
├── README.md             # This file
└── sample_portfolio.xlsx # Sample data file
```

## 🎓 Code Features

- **Well-commented** - Easy to understand and modify
- **Simple design** - Prioritizes simplicity over complexity
- **Modular** - Organized into reusable modules
- **Error handling** - Graceful error messages
- **Responsive UI** - Works on desktop and mobile

## 🛠️ Development

### Adding New Visualizations
Edit `modules/visualizations.py` to add new charts

### Customizing Fund Categories
Modify `extract_category_from_fund_name()` in `modules/utils.py`

### Changing Analysis Prompts
Edit `prepare_analysis_prompt()` in `modules/llm_handler.py`

## 📚 Documentation

See [SETUP_GUIDE.md](SETUP_GUIDE.md) for:
- Detailed setup instructions
- Troubleshooting guide
- Learning resources
- Advanced features

## ⚠️ Disclaimer

This tool is for **informational purposes only** and NOT investment advice. Past performance does not guarantee future results. Always consult with a financial advisor before making investment decisions.

## 📄 License

This project is provided as-is for educational use.

## 🤝 Support

For issues or questions:
1. Check [SETUP_GUIDE.md](SETUP_GUIDE.md) troubleshooting section
2. Review code comments and docstrings
3. Verify all dependencies are installed

## 🎉 Happy Analyzing!

Start by uploading your portfolio and exploring the insights. Enjoy!

---

**Built with** ❤️ using Streamlit, Pandas, and OpenAI
