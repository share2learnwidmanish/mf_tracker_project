"""
===============================================================================
Mutual Fund Portfolio Analyzer
===============================================================================
A simple and user-friendly tool to analyze Mutual Fund investments.

Features:
- Upload MF investment data from Excel
- Visualize portfolio distribution by category
- Get AI-powered analysis with current and expected returns
- Custom LLM integration or default LLM support

Author: Financial Advisor
Stack: Streamlit, Pandas, Plotly, OpenAI
===============================================================================
"""

import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import datetime
import os

# Import custom modules
from modules.data_loader import load_excel_file, validate_data
from modules.llm_handler import get_llm_analysis, test_llm_connection
from modules.visualizations import create_category_chart, create_returns_chart, create_allocation_pie, create_risk_chart, create_monthly_trend
from modules.utils import extract_category_from_fund_name, calculate_returns

# ============================================================================
# PAGE CONFIGURATION
# ============================================================================
st.set_page_config(
    page_title="MF Portfolio Analyzer",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better UI
st.markdown("""
    <style>
    .main-header {
        font-size: 2.5em;
        font-weight: bold;
        color: #1f77b4;
        margin-bottom: 10px;
    }
    .section-header {
        font-size: 1.8em;
        font-weight: bold;
        color: #2c3e50;
        margin-top: 20px;
        margin-bottom: 10px;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 20px;
        border-radius: 10px;
        margin: 10px 0;
    }
    </style>
""", unsafe_allow_html=True)

# ============================================================================
# SIDEBAR - CONFIGURATION & SETTINGS
# ============================================================================
st.sidebar.markdown("### ⚙️ Configuration")

# LLM Configuration Section
with st.sidebar.expander("🤖 LLM Settings", expanded=False):
    st.write("**Configure your LLM provider**")
    
    use_custom_llm = st.checkbox(
        "Use Custom LLM (API)",
        value=False,
        help="Toggle to use your own LLM API or default OpenAI"
    )
    
    if use_custom_llm:
        st.info("🔗 Custom LLM Configuration")
        custom_api_url = st.text_input(
            "API Base URL",
            placeholder="https://api.example.com/v1",
            help="Enter your LLM provider's base URL"
        )
        custom_api_key = st.text_input(
            "API Key",
            type="password",
            placeholder="sk-...",
            help="Enter your API key securely"
        )
        
        # Test connection button
        if st.button("🔍 Test Connection", key="test_custom_llm"):
            is_valid = test_llm_connection(
                api_url=custom_api_url,
                api_key=custom_api_key,
                use_custom=True
            )
            if is_valid:
                st.success("✅ Connection successful!")
            else:
                st.error("❌ Connection failed. Please check your credentials.")
    else:
        st.info("ℹ️ Using Default OpenAI API")
        default_api_key = st.text_input(
            "OpenAI API Key",
            type="password",
            placeholder="sk-...",
            help="Enter your OpenAI API key (get from https://platform.openai.com)"
        )
        
        if st.button("🔍 Test OpenAI Connection", key="test_default_llm"):
            is_valid = test_llm_connection(
                api_key=default_api_key,
                use_custom=False
            )
            if is_valid:
                st.success("✅ OpenAI connection successful!")
            else:
                st.error("❌ Connection failed. Check your API key.")

# Store LLM config in session
if use_custom_llm and custom_api_url and custom_api_key:
    st.session_state.llm_config = {
        "use_custom": True,
        "api_url": custom_api_url,
        "api_key": custom_api_key
    }
elif not use_custom_llm and default_api_key:
    st.session_state.llm_config = {
        "use_custom": False,
        "api_key": default_api_key
    }
else:
    st.session_state.llm_config = None

# Help Section
with st.sidebar.expander("📚 Help & Instructions", expanded=False):
    st.markdown("""
    **How to use this tool:**
    
    1. **Upload Data**: Use the "📁 Upload Data" section to upload your MF investment Excel file
    2. **File Format**: Excel must have columns: Fund Name, Invested Value, Current Value, Month
    3. **View Dashboard**: After upload, you'll see portfolio analysis and visualizations
    4. **AI Analysis**: Configure LLM settings and get AI-powered insights
    5. **Download**: Export analysis results as needed
    
    **Sample Excel Format:**
    | Fund Name | Invested Value | Current Value | Month |
    |-----------|----------------|---------------|-------|
    | HDFC Growth | 50000 | 55000 | 2025-02 |
    | ICICI Prudential | 30000 | 32000 | 2025-01 |
    """)

# ============================================================================
# MAIN CONTENT AREA
# ============================================================================
st.markdown('<div class="main-header">📊 Mutual Fund Portfolio Analyzer</div>', unsafe_allow_html=True)
st.markdown("Analyze, visualize, and get AI insights on your MF investments")

# Initialize session state for data
if "portfolio_data" not in st.session_state:
    st.session_state.portfolio_data = None

# ============================================================================
# SECTION 1: DATA UPLOAD
# ============================================================================
st.markdown('<div class="section-header">📁 Upload Your Portfolio Data</div>', unsafe_allow_html=True)

col1, col2 = st.columns([3, 1])

with col1:
    uploaded_file = st.file_uploader(
        "Upload your Mutual Fund data (Excel file)",
        type=["xlsx", "xls"],
        help="File should contain columns: Fund Name, Invested Value, Current Value, Month"
    )

with col2:
    st.markdown("**File Requirements:**")
    st.markdown("""
    - Format: .xlsx or .xls
    - Columns: Fund Name, Invested Value, Current Value, Month
    - No empty rows/columns
    """)

# Process uploaded file
if uploaded_file is not None:
    try:
        # Load data
        portfolio_data = load_excel_file(uploaded_file)
        
        # Validate data
        is_valid, message = validate_data(portfolio_data)
        
        if is_valid:
            st.session_state.portfolio_data = portfolio_data
            st.success(f"✅ Data loaded successfully! {len(portfolio_data)} funds found.")
            
            # Show data preview
            with st.expander("👀 Preview uploaded data", expanded=False):
                st.dataframe(
                    portfolio_data,
                    use_container_width=True,
                    hide_index=True
                )
        else:
            st.error(f"❌ Data validation failed: {message}")
    
    except Exception as e:
        st.error(f"❌ Error loading file: {str(e)}")

# ============================================================================
# SECTION 2: PORTFOLIO DASHBOARD (only show if data loaded)
# ============================================================================
if st.session_state.portfolio_data is not None:
    data = st.session_state.portfolio_data
    
    # Calculate key metrics
    total_invested = data["Invested Value"].sum()
    total_current = data["Current Value"].sum()
    overall_return = total_current - total_invested
    overall_return_pct = (overall_return / total_invested) * 100 if total_invested > 0 else 0
    
    st.markdown('<div class="section-header">💼 Portfolio Summary</div>', unsafe_allow_html=True)
    
    # Display key metrics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Total Invested", f"₹{total_invested:,.0f}", delta=None)
    
    with col2:
        st.metric("Current Value", f"₹{total_current:,.0f}", delta=None)
    
    with col3:
        st.metric(
            "Total Return",
            f"₹{overall_return:,.0f}",
            delta=f"{overall_return_pct:.2f}%"
        )
    
    with col4:
        num_funds = len(data)
        st.metric("Number of Funds", num_funds, delta=None)
    
    # ========================================================================
    # SECTION 3: VISUALIZATIONS
    # ========================================================================
    st.markdown('<div class="section-header">📈 Portfolio Analysis</div>', unsafe_allow_html=True)
    
    # Add category column to data
    data["Category"] = data["Fund Name"].apply(extract_category_from_fund_name)
    
    # Create two-column layout for charts
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Investment by Fund Category")
        category_chart = create_category_chart(data)
        st.plotly_chart(category_chart, use_container_width=True)
    
    with col2:
        st.subheader("Fund Wise Returns")
        # Calculate returns for each fund
        data["Return Amount"] = data["Current Value"] - data["Invested Value"]
        data["Return %"] = (data["Return Amount"] / data["Invested Value"]) * 100
        
        returns_chart = px.bar(
            data.sort_values("Return %", ascending=True),
            y="Fund Name",
            x="Return %",
            title="Return % by Fund",
            color="Return %",
            color_continuous_scale="RdYlGn",
            labels={"Return %": "Return Percentage (%)"}
        )
        returns_chart.update_layout(height=400, showlegend=False)
        st.plotly_chart(returns_chart, use_container_width=True)
    
    # ========================================================================
    # SECTION 4: DETAILED PORTFOLIO TABLE
    # ========================================================================
    st.markdown('<div class="section-header">📋 Detailed Portfolio View</div>', unsafe_allow_html=True)
    
    # Prepare display data
    display_data = data.copy()
    display_data["Invested Value"] = display_data["Invested Value"].apply(lambda x: f"₹{x:,.0f}")
    display_data["Current Value"] = display_data["Current Value"].apply(lambda x: f"₹{x:,.0f}")
    display_data["Return Amount"] = display_data["Return Amount"].apply(lambda x: f"₹{x:,.0f}")
    display_data["Return %"] = display_data["Return %"].apply(lambda x: f"{x:.2f}%")
    
    display_columns = ["Fund Name", "Category", "Invested Value", "Current Value", "Return Amount", "Return %", "Month"]
    st.dataframe(
        display_data[display_columns],
        use_container_width=True,
        hide_index=True
    )
    
    # ========================================================================
    # SECTION 5: AI-POWERED ANALYSIS
    # ========================================================================
    st.markdown('<div class="section-header">🤖 AI-Powered Analysis</div>', unsafe_allow_html=True)
    
    if st.session_state.llm_config is None:
        st.warning(
            "⚠️ LLM not configured. Please configure your LLM settings in the sidebar "
            "to get AI-powered analysis with expected returns."
        )
    else:
        if st.button("🔮 Generate AI Analysis", key="generate_analysis"):
            with st.spinner("🤔 Analyzing your portfolio with AI..."):
                try:
                    # Prepare data for LLM
                    portfolio_summary = f"""
                    Portfolio Summary:
                    - Total Invested: ₹{total_invested:,.0f}
                    - Current Value: ₹{total_current:,.0f}
                    - Overall Return: ₹{overall_return:,.0f} ({overall_return_pct:.2f}%)
                    - Number of Funds: {num_funds}
                    
                    Fund Details:
                    {data[['Fund Name', 'Invested Value', 'Current Value', 'Return %', 'Category']].to_string()}
                    """
                    
                    # Get LLM analysis
                    analysis_result = get_llm_analysis(
                        portfolio_summary,
                        st.session_state.llm_config
                    )
                    
                    if analysis_result["success"]:
                        st.subheader("📊 AI Analysis Results")
                        st.markdown(analysis_result["analysis"])
                        
                        # If analysis includes table data, display it
                        if "table_data" in analysis_result:
                            st.subheader("Projected Returns (Next 1 Year)")
                            st.dataframe(
                                analysis_result["table_data"],
                                use_container_width=True,
                                hide_index=True
                            )
                    else:
                        st.error(f"❌ Analysis failed: {analysis_result['error']}")
                
                except Exception as e:
                    st.error(f"❌ Error generating analysis: {str(e)}")
    
    # ========================================================================
    # SECTION 6: EXPORT OPTIONS
    # ========================================================================
    st.markdown('<div class="section-header">💾 Export & Download</div>', unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        # Export as Excel
        if st.button("📥 Download as Excel"):
            try:
                from io import BytesIO
                output = BytesIO()
                
                with pd.ExcelWriter(output, engine='openpyxl') as writer:
                    data.to_excel(writer, sheet_name='Portfolio', index=False)
                
                output.seek(0)
                st.download_button(
                    label="💾 Download Excel File",
                    data=output.getvalue(),
                    file_name=f"MF_Portfolio_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx",
                    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
                )
            except Exception as e:
                st.error(f"Error exporting: {str(e)}")
    
    with col2:
        # Export as CSV
        csv = data.to_csv(index=False)
        st.download_button(
            label="📄 Download as CSV",
            data=csv,
            file_name=f"MF_Portfolio_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
            mime="text/csv"
        )
    
    with col3:
        st.info("ℹ️ Exports include all portfolio data and calculated returns")

# ============================================================================
# FOOTER
# ============================================================================
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #666; font-size: 0.9em;">
    <p>Mutual Fund Portfolio Analyzer v1.0</p>
    <p>Built with ❤️ using Streamlit, Pandas, and OpenAI</p>
    <p><em>Disclaimer: This tool is for informational purposes only and not investment advice.</em></p>
</div>
""", unsafe_allow_html=True)
