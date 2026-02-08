"""
===============================================================================
Visualizations Module
===============================================================================
Create interactive charts and visualizations for portfolio analysis.

Functions:
- create_category_chart(): Bar chart of investment by category
- create_returns_chart(): Chart showing current and expected returns
- create_allocation_pie(): Pie chart of portfolio allocation
===============================================================================
"""

import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
from typing import Optional


def create_category_chart(data: pd.DataFrame) -> go.Figure:
    """
    Create a bar chart showing investment amount by fund category.
    
    Args:
        data: DataFrame with columns 'Category' and 'Invested Value'
    
    Returns:
        plotly.graph_objects.Figure: Bar chart
    """
    # Group by category and sum invested values
    category_data = data.groupby("Category")["Invested Value"].sum().reset_index()
    category_data = category_data.sort_values("Invested Value", ascending=True)
    
    # Create bar chart
    fig = px.bar(
        category_data,
        y="Category",
        x="Invested Value",
        title="Investment Amount by Fund Category",
        labels={
            "Invested Value": "Amount Invested (₹)",
            "Category": "Fund Category"
        },
        color="Invested Value",
        color_continuous_scale="Viridis"
    )
    
    # Format x-axis labels as currency
    fig.update_xaxes(tickformat="$,")
    
    # Add value labels on bars
    fig.update_traces(
        text=[f"₹{x:,.0f}" for x in category_data["Invested Value"]],
        textposition='outside'
    )
    
    fig.update_layout(
        height=400,
        showlegend=False,
        hovermode='closest'
    )
    
    return fig


def create_returns_chart(data: pd.DataFrame) -> go.Figure:
    """
    Create a chart showing current returns vs invested amount.
    
    Args:
        data: DataFrame with portfolio data
    
    Returns:
        plotly.graph_objects.Figure: Comparison chart
    """
    # Calculate returns
    chart_data = data[["Fund Name", "Invested Value", "Current Value"]].copy()
    chart_data["Return"] = chart_data["Current Value"] - chart_data["Invested Value"]
    
    # Create figure with secondary y-axis
    fig = go.Figure()
    
    # Add invested value bars
    fig.add_trace(go.Bar(
        x=chart_data["Fund Name"],
        y=chart_data["Invested Value"],
        name="Invested Value",
        marker_color='lightblue'
    ))
    
    # Add current value bars
    fig.add_trace(go.Bar(
        x=chart_data["Fund Name"],
        y=chart_data["Current Value"],
        name="Current Value",
        marker_color='darkblue'
    ))
    
    fig.update_layout(
        barmode='group',
        title="Invested vs Current Value",
        xaxis_title="Fund Name",
        yaxis_title="Amount (₹)",
        height=400,
        hovermode='x unified'
    )
    
    return fig


def create_allocation_pie(data: pd.DataFrame) -> go.Figure:
    """
    Create a pie chart showing portfolio allocation by category.
    
    Args:
        data: DataFrame with 'Category' and 'Invested Value' columns
    
    Returns:
        plotly.graph_objects.Figure: Pie chart
    """
    # Group by category
    allocation_data = data.groupby("Category")["Invested Value"].sum().reset_index()
    
    # Create pie chart
    fig = px.pie(
        allocation_data,
        values="Invested Value",
        names="Category",
        title="Portfolio Allocation by Category",
        color_discrete_sequence=px.colors.qualitative.Set3
    )
    
    # Update hover text to show currency format
    fig.update_traces(
        textposition='inside',
        textinfo='percent+label',
        hovertemplate='<b>%{label}</b><br>Amount: ₹%{value:,.0f}<br>Percentage: %{percent}<extra></extra>'
    )
    
    fig.update_layout(height=400)
    
    return fig


def create_risk_chart(data: pd.DataFrame) -> go.Figure:
    """
    Create a visualization of risk metrics by fund.
    
    Args:
        data: DataFrame with portfolio data and calculated returns
    
    Returns:
        plotly.graph_objects.Figure: Risk analysis chart
    """
    # Calculate return percentage for each fund
    chart_data = data.copy()
    chart_data["Return %"] = ((chart_data["Current Value"] - chart_data["Invested Value"]) 
                               / chart_data["Invested Value"] * 100)
    
    # Color code based on performance
    colors = ['red' if x < 0 else 'yellow' if x < 10 else 'green' 
              for x in chart_data["Return %"]]
    
    fig = px.scatter(
        chart_data,
        x="Invested Value",
        y="Return %",
        size="Current Value",
        hover_name="Fund Name",
        color="Return %",
        color_continuous_scale="RdYlGn",
        title="Risk-Return Profile",
        labels={
            "Invested Value": "Investment Amount (₹)",
            "Return %": "Return %",
            "Current Value": "Current Value (₹)"
        }
    )
    
    # Add horizontal line at 0% return
    fig.add_hline(y=0, line_dash="dash", line_color="gray", opacity=0.5)
    
    fig.update_layout(height=400, hovermode='closest')
    
    return fig


def create_monthly_trend(data: pd.DataFrame) -> go.Figure:
    """
    Create a trend chart showing investment over months.
    
    Args:
        data: DataFrame with 'Month' and 'Invested Value' columns
    
    Returns:
        plotly.graph_objects.Figure: Line chart
    """
    # Group by month and sum
    if "Month" not in data.columns:
        return go.Figure()
    
    trend_data = data.groupby("Month").agg({
        "Invested Value": "sum",
        "Current Value": "sum"
    }).reset_index()
    
    # Calculate monthly returns
    trend_data["Month Return"] = trend_data["Current Value"] - trend_data["Invested Value"]
    
    fig = go.Figure()
    
    fig.add_trace(go.Scatter(
        x=trend_data["Month"],
        y=trend_data["Invested Value"],
        mode='lines+markers',
        name='Total Invested',
        line=dict(color='blue')
    ))
    
    fig.add_trace(go.Scatter(
        x=trend_data["Month"],
        y=trend_data["Current Value"],
        mode='lines+markers',
        name='Current Value',
        line=dict(color='green')
    ))
    
    fig.update_layout(
        title="Portfolio Value Over Time",
        xaxis_title="Month",
        yaxis_title="Amount (₹)",
        height=400,
        hovermode='x unified'
    )
    
    return fig
