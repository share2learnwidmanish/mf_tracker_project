"""
===============================================================================
Data Loader Module
===============================================================================
Handles loading, validating, and preparing Excel data for analysis.

Functions:
- load_excel_file(): Read and parse Excel files
- validate_data(): Validate required columns and data types
- clean_data(): Clean and prepare data for analysis
===============================================================================
"""

import pandas as pd
import streamlit as st
from typing import Tuple

# Required columns for the Excel file
REQUIRED_COLUMNS = ["Fund Name", "Invested Value", "Current Value", "Month"]


def load_excel_file(uploaded_file) -> pd.DataFrame:
    """
    Load Excel file and return as DataFrame.
    
    Args:
        uploaded_file: Streamlit uploaded file object
    
    Returns:
        pandas.DataFrame: Loaded data
    
    Raises:
        ValueError: If file cannot be read
        KeyError: If required columns are missing
    """
    try:
        # Read Excel file with explicit header row
        df = pd.read_excel(uploaded_file, sheet_name=0, header=0)
        
        # Clean column names (strip whitespace and special characters)
        df.columns = df.columns.str.strip().str.replace('\t', ' ').str.replace('\n', ' ')
        
        # Remove completely empty rows
        df = df.dropna(how='all')
        
        # Remove completely empty columns
        df = df.dropna(axis=1, how='all')
        
        # Rename columns to standard format - be very flexible
        new_columns = {}
        for col in df.columns:
            col_normalized = col.lower().strip().replace(" ", "").replace("_", "").replace("\t", "").replace("\n", "")
            
            if "fund" in col_normalized:
                new_columns[col] = "Fund Name"
            elif "invested" in col_normalized and "value" in col_normalized:
                new_columns[col] = "Invested Value"
            elif "invested" in col_normalized and "amount" in col_normalized:
                new_columns[col] = "Invested Value"
            elif "current" in col_normalized and "value" in col_normalized:
                new_columns[col] = "Current Value"
            elif "current" in col_normalized and "amount" in col_normalized:
                new_columns[col] = "Current Value"
            elif "month" in col_normalized or "date" in col_normalized:
                new_columns[col] = "Month"
            else:
                new_columns[col] = col
        
        df = df.rename(columns=new_columns)
        
        # If Month column is missing or empty, create a default one with current month
        if "Month" not in df.columns or df["Month"].isnull().all():
            from datetime import datetime
            current_month = datetime.now().strftime("%Y-%m-01")
            df["Month"] = current_month
        
        # Filter to only keep the required columns if they exist
        cols_to_keep = ["Fund Name", "Invested Value", "Current Value", "Month"]
        existing_cols = [c for c in cols_to_keep if c in df.columns]
        
        if existing_cols:
            df = df[existing_cols]
        
        return df
    
    except Exception as e:
        raise ValueError(f"Could not read Excel file: {str(e)}")


def validate_data(data: pd.DataFrame) -> Tuple[bool, str]:
    """
    Validate if data has all required columns and correct data types.
    
    Args:
        data: pandas DataFrame to validate
    
    Returns:
        Tuple of (is_valid: bool, message: str)
    """
    # Check if DataFrame is empty
    if data.empty:
        return False, "Excel file is empty"
    
    available_cols = list(data.columns)
    
    # Check for required columns
    required = ["Fund Name", "Invested Value", "Current Value"]
    missing_columns = [col for col in required if col not in data.columns]
    
    if missing_columns:
        return False, f"Missing required columns: {', '.join(missing_columns)}. Found columns: {', '.join(available_cols)}"
    
    # Check for empty rows in key columns
    check_cols = ["Fund Name", "Invested Value", "Current Value"]
    if data[check_cols].isnull().any().any():
        return False, "Data contains empty cells in required columns"
    
    # Validate numeric columns
    for col in ["Invested Value", "Current Value"]:
        try:
            data[col] = pd.to_numeric(data[col], errors='coerce')
            if data[col].isnull().any():
                return False, f"Column '{col}' contains non-numeric values"
        except:
            return False, f"Cannot convert '{col}' to numeric"
    
    # Validate Month column if it exists
    if "Month" in data.columns:
        try:
            data["Month"] = pd.to_datetime(data["Month"], errors='coerce')
            if data["Month"].isnull().any():
                # Fill with current month if invalid dates
                from datetime import datetime
                current_month = datetime.now().strftime("%Y-%m-01")
                data["Month"] = current_month
        except:
            from datetime import datetime
            current_month = datetime.now().strftime("%Y-%m-01")
            data["Month"] = current_month
    
    # Check for positive values
    if (data["Invested Value"] <= 0).any():
        return False, "Invested Value must be greater than 0"
    
    if (data["Current Value"] < 0).any():
        return False, "Current Value cannot be negative"
    
    return True, "Data validation successful"


def clean_data(data: pd.DataFrame) -> pd.DataFrame:
    """
    Clean and prepare data for analysis.
    
    Args:
        data: pandas DataFrame to clean
    
    Returns:
        pandas.DataFrame: Cleaned data
    """
    data = data.copy()
    
    # Remove leading/trailing whitespace from text columns
    for col in data.select_dtypes(include=['object']).columns:
        if col != "Month":  # Skip Month if it's datetime
            data[col] = data[col].str.strip()
    
    # Convert columns to proper types
    data["Invested Value"] = pd.to_numeric(data["Invested Value"], errors='coerce')
    data["Current Value"] = pd.to_numeric(data["Current Value"], errors='coerce')
    data["Month"] = pd.to_datetime(data["Month"], errors='coerce')
    
    # Remove any rows with NaN values after conversion
    data = data.dropna()
    
    return data


def get_data_summary(data: pd.DataFrame) -> dict:
    """
    Get summary statistics about the portfolio.
    
    Args:
        data: pandas DataFrame with portfolio data
    
    Returns:
        dict: Summary statistics
    """
    summary = {
        "total_invested": data["Invested Value"].sum(),
        "total_current_value": data["Current Value"].sum(),
        "number_of_funds": len(data),
        "date_range": f"{data['Month'].min().strftime('%Y-%m')} to {data['Month'].max().strftime('%Y-%m')}",
        "average_fund_value": data["Invested Value"].mean(),
        "min_invested": data["Invested Value"].min(),
        "max_invested": data["Invested Value"].max()
    }
    
    return summary
