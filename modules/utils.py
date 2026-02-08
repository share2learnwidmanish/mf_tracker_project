"""
===============================================================================
Utilities Module
===============================================================================
Helper functions for data processing and calculations.

Functions:
- extract_category_from_fund_name(): Identify fund category from name
- calculate_returns(): Calculate various return metrics
- format_currency(): Format numbers as currency
===============================================================================
"""

import pandas as pd
from typing import Dict, List, Tuple


def extract_category_from_fund_name(fund_name: str) -> str:
    """
    Extract fund category from fund name using keyword matching.
    
    This is a simple keyword-based approach. In production, you might want to
    use a lookup database or API.
    
    Args:
        fund_name: Name of the mutual fund
    
    Returns:
        str: Identified category or 'Other' if not recognized
    """
    fund_name_lower = fund_name.lower()
    
    # Define category keywords
    category_keywords = {
        "Large Cap": ["large", "bluechip"],
        "Mid Cap": ["mid", "midcap"],
        "Small Cap": ["small", "smallcap"],
        "Hybrid": ["hybrid", "balanced", "conservative", "aggressive"],
        "Debt": ["debt", "bond", "fixed", "income"],
        "Liquid": ["liquid", "money market", "overnight"],
        "Gold": ["gold", "precious metal"],
        "International": ["international", "global", "overseas", "us", "japan", "europe"],
        "Index": ["index", "nifty", "sensex"],
        "Dividend": ["dividend", "yield"]
    }
    
    # Check which category matches
    for category, keywords in category_keywords.items():
        for keyword in keywords:
            if keyword in fund_name_lower:
                return category
    
    # Default category
    return "Equity Growth"


def calculate_returns(invested: float, current: float) -> Dict[str, float]:
    """
    Calculate various return metrics.
    
    Args:
        invested: Invested amount
        current: Current value
    
    Returns:
        dict: Dictionary with return calculations
    """
    return_amount = current - invested
    return_percentage = (return_amount / invested * 100) if invested > 0 else 0
    
    return {
        "return_amount": return_amount,
        "return_percentage": return_percentage,
        "absolute_gain": return_amount,
        "gain_ratio": current / invested if invested > 0 else 0
    }


def format_currency(amount: float, currency_symbol: str = "₹") -> str:
    """
    Format a number as currency string.
    
    Args:
        amount: Amount to format
        currency_symbol: Currency symbol (default: ₹)
    
    Returns:
        str: Formatted currency string
    """
    return f"{currency_symbol}{amount:,.2f}"


def get_risk_rating(return_percentage: float) -> Tuple[str, str]:
    """
    Get risk rating based on return percentage.
    
    Args:
        return_percentage: Return percentage
    
    Returns:
        tuple: (rating_name, emoji)
    """
    if return_percentage < -10:
        return "High Loss", "🔴"
    elif return_percentage < 0:
        return "Loss", "🟠"
    elif return_percentage < 5:
        return "Low Return", "🟡"
    elif return_percentage < 15:
        return "Good Return", "🟢"
    else:
        return "Excellent Return", "🟢🟢"


def calculate_portfolio_metrics(data: pd.DataFrame) -> Dict[str, float]:
    """
    Calculate comprehensive portfolio metrics.
    
    Args:
        data: DataFrame with portfolio data
    
    Returns:
        dict: Portfolio metrics
    """
    total_invested = data["Invested Value"].sum()
    total_current = data["Current Value"].sum()
    total_return = total_current - total_invested
    
    metrics = {
        "total_invested": total_invested,
        "total_current_value": total_current,
        "total_return": total_return,
        "return_percentage": (total_return / total_invested * 100) if total_invested > 0 else 0,
        "number_of_funds": len(data),
        "average_fund_size": total_invested / len(data) if len(data) > 0 else 0,
        "best_performing": data.loc[(data["Current Value"] - data["Invested Value"]).idxmax(), "Fund Name"] if len(data) > 0 else "N/A",
        "worst_performing": data.loc[(data["Current Value"] - data["Invested Value"]).idxmin(), "Fund Name"] if len(data) > 0 else "N/A"
    }
    
    return metrics


def get_category_statistics(data: pd.DataFrame) -> pd.DataFrame:
    """
    Get statistics grouped by fund category.
    
    Args:
        data: DataFrame with portfolio data including 'Category' column
    
    Returns:
        pd.DataFrame: Category statistics
    """
    category_stats = data.groupby("Category").agg({
        "Invested Value": ["sum", "mean", "count"],
        "Current Value": "sum"
    }).reset_index()
    
    # Flatten column names
    category_stats.columns = ["Category", "Total Invested", "Avg Fund Size", "Count", "Current Value"]
    
    # Calculate returns
    category_stats["Return Amount"] = category_stats["Current Value"] - category_stats["Total Invested"]
    category_stats["Return %"] = (category_stats["Return Amount"] / category_stats["Total Invested"] * 100)
    
    return category_stats


def validate_llm_response(response: str) -> bool:
    """
    Validate if LLM response is meaningful and complete.
    
    Args:
        response: LLM response text
    
    Returns:
        bool: True if response is valid
    """
    # Check minimum length
    if len(response.strip()) < 50:
        return False
    
    # Check if response contains expected keywords
    keywords = ["portfolio", "fund", "return", "risk", "investment"]
    keyword_count = sum(1 for keyword in keywords if keyword.lower() in response.lower())
    
    # Should contain at least 2 relevant keywords
    return keyword_count >= 2


def get_fund_recommendations(data: pd.DataFrame, top_n: int = 3) -> List[Dict[str, str]]:
    """
    Get top performing funds for recommendation.
    
    Args:
        data: DataFrame with portfolio data
        top_n: Number of top funds to return
    
    Returns:
        list: List of top performing funds with their metrics
    """
    data_copy = data.copy()
    data_copy["Return %"] = ((data_copy["Current Value"] - data_copy["Invested Value"]) 
                              / data_copy["Invested Value"] * 100)
    
    top_funds = data_copy.nlargest(top_n, "Return %")[["Fund Name", "Return %", "Category"]]
    
    recommendations = []
    for _, row in top_funds.iterrows():
        recommendations.append({
            "fund_name": row["Fund Name"],
            "return_percentage": f"{row['Return %']:.2f}%",
            "category": row["Category"],
            "status": "Top Performer"
        })
    
    return recommendations
