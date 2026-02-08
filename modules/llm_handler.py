"""
===============================================================================
LLM Handler Module
===============================================================================
Handles integration with LLM providers (OpenAI or custom API).

Functions:
- get_llm_analysis(): Get AI-powered portfolio analysis
- test_llm_connection(): Test API connectivity
- prepare_analysis_prompt(): Create structured prompts for LLM
===============================================================================
"""

import requests
import json
from typing import Dict, Any
import streamlit as st

# OpenAI API endpoint
OPENAI_API_URL = "https://api.openai.com/v1/chat/completions"


def test_llm_connection(api_url: str = None, api_key: str = None, use_custom: bool = False) -> bool:
    """
    Test connection to LLM API.
    
    Args:
        api_url: API endpoint URL (for custom LLM)
        api_key: API key for authentication
        use_custom: Whether to use custom LLM or OpenAI
    
    Returns:
        bool: True if connection successful, False otherwise
    """
    try:
        if use_custom and api_url:
            # Test custom LLM connection
            headers = {
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json"
            }
            payload = {
                "messages": [{"role": "user", "content": "Say 'OK' in one word"}],
                "model": "gpt-3.5-turbo",
                "max_tokens": 10
            }
            response = requests.post(api_url, headers=headers, json=payload, timeout=5)
        else:
            # Test OpenAI connection
            headers = {
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json"
            }
            payload = {
                "messages": [{"role": "user", "content": "Say 'OK' in one word"}],
                "model": "gpt-3.5-turbo",
                "max_tokens": 10
            }
            response = requests.post(OPENAI_API_URL, headers=headers, json=payload, timeout=5)
        
        return response.status_code == 200
    
    except Exception as e:
        print(f"Connection test failed: {str(e)}")
        return False


def prepare_analysis_prompt(portfolio_summary: str) -> str:
    """
    Prepare a structured prompt for LLM analysis.
    
    Args:
        portfolio_summary: Summary of portfolio data
    
    Returns:
        str: Formatted prompt for LLM
    """
    prompt = f"""You are a financial advisor with 20+ years of experience in the Indian stock market and mutual fund industry.

Analyze the following mutual fund portfolio and provide insights:

{portfolio_summary}

Please provide:
1. Brief assessment of portfolio diversification and allocation
2. Risk analysis based on current holdings
3. Recommendations for improvement
4. Estimated returns for next 1 year (conservative, moderate, aggressive scenarios)

Format your response clearly with sections and bullet points.
Keep analysis concise but informative."""
    
    return prompt


def get_llm_analysis(portfolio_summary: str, llm_config: Dict[str, Any]) -> Dict[str, Any]:
    """
    Get AI-powered analysis from LLM.
    
    Args:
        portfolio_summary: Summary of portfolio data
        llm_config: LLM configuration dict with api_url, api_key, and use_custom flag
    
    Returns:
        dict: Response with success status and analysis text
    """
    try:
        # Prepare prompt
        prompt = prepare_analysis_prompt(portfolio_summary)
        
        # Prepare headers and payload
        if llm_config.get("use_custom"):
            # Custom LLM API
            api_url = llm_config.get("api_url")
            api_key = llm_config.get("api_key")
            headers = {
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json"
            }
        else:
            # OpenAI API
            api_url = OPENAI_API_URL
            api_key = llm_config.get("api_key")
            headers = {
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json"
            }
        
        payload = {
            "messages": [
                {
                    "role": "system",
                    "content": "You are a financial advisor specializing in mutual funds. Provide clear, actionable insights."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            "model": "gpt-3.5-turbo",
            "temperature": 0.7,
            "max_tokens": 1500
        }
        
        # Make API request
        response = requests.post(api_url, headers=headers, json=payload, timeout=30)
        
        if response.status_code == 200:
            result = response.json()
            analysis_text = result['choices'][0]['message']['content']
            
            return {
                "success": True,
                "analysis": analysis_text,
                "tokens_used": result.get('usage', {}).get('total_tokens', 0)
            }
        else:
            error_msg = response.json().get('error', {}).get('message', 'Unknown error')
            return {
                "success": False,
                "error": f"API returned status {response.status_code}: {error_msg}"
            }
    
    except requests.exceptions.Timeout:
        return {
            "success": False,
            "error": "Request timed out. Please check your internet connection or API endpoint."
        }
    except requests.exceptions.ConnectionError:
        return {
            "success": False,
            "error": "Could not connect to API. Check your API URL and internet connection."
        }
    except json.JSONDecodeError:
        return {
            "success": False,
            "error": "Invalid JSON response from API. Check your API endpoint."
        }
    except Exception as e:
        return {
            "success": False,
            "error": f"Unexpected error: {str(e)}"
        }


def extract_expected_returns(analysis_text: str) -> dict:
    """
    Extract expected return percentages from LLM analysis (if explicitly mentioned).
    
    Args:
        analysis_text: Full LLM analysis text
    
    Returns:
        dict: Expected returns data
    """
    # This is a simple parser - in production, you might use regex or NLP
    # For now, it returns a placeholder
    return {
        "conservative": "Not extracted",
        "moderate": "Not extracted",
        "aggressive": "Not extracted"
    }
