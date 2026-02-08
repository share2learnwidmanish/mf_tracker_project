"""
===============================================================================
Quick Start Script for Windows
===============================================================================
This script helps you set up and run the Mutual Fund Portfolio Analyzer
with just a few clicks!

Run this with: python quickstart.py
===============================================================================
"""

import os
import sys
import subprocess
import platform
from pathlib import Path

def print_header(text):
    """Print formatted header"""
    print("\n" + "="*70)
    print(f"  {text}")
    print("="*70 + "\n")

def check_python_version():
    """Check if Python version is 3.8+"""
    print_header("✓ Checking Python Version")
    
    version = sys.version_info
    print(f"Python Version: {version.major}.{version.minor}.{version.micro}")
    
    if version.major >= 3 and version.minor >= 8:
        print("✅ Python version is compatible!")
        return True
    else:
        print("❌ Python 3.8+ required!")
        return False

def check_venv():
    """Check if virtual environment exists"""
    print_header("✓ Checking Virtual Environment")
    
    venv_path = Path(".venv")
    
    if venv_path.exists():
        print("✅ Virtual environment found at .venv/")
        return True
    else:
        print("⚠️  Virtual environment not found")
        return False

def create_venv():
    """Create virtual environment"""
    print_header("📦 Creating Virtual Environment")
    
    try:
        subprocess.run([sys.executable, "-m", "venv", ".venv"], check=True)
        print("✅ Virtual environment created!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Error creating virtual environment: {e}")
        return False

def activate_venv_instructions():
    """Print activation instructions"""
    print_header("🔌 Activate Virtual Environment")
    
    if platform.system() == "Windows":
        print("Run this command in PowerShell:")
        print("  .venv\\Scripts\\Activate.ps1")
        print("\nIf you get an execution policy error, run:")
        print("  Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser")
    else:
        print("Run this command:")
        print("  source .venv/bin/activate")
    
    return input("\n✓ Press Enter once you've activated the virtual environment... ") or True

def install_requirements():
    """Install requirements from requirements.txt"""
    print_header("📥 Installing Dependencies")
    
    try:
        # Get the path to pip in the virtual environment
        if platform.system() == "Windows":
            pip_path = ".venv\\Scripts\\pip"
        else:
            pip_path = ".venv/bin/pip"
        
        # Upgrade pip first
        print("Upgrading pip...")
        subprocess.run([sys.executable, "-m", "pip", "install", "--upgrade", "pip"], check=True)
        
        # Install requirements
        print("\nInstalling required packages...")
        subprocess.run([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"], check=True)
        
        print("\n✅ All dependencies installed!")
        return True
    
    except subprocess.CalledProcessError as e:
        print(f"❌ Error installing dependencies: {e}")
        return False

def verify_installation():
    """Verify all required packages are installed"""
    print_header("✓ Verifying Installation")
    
    required_packages = [
        'streamlit',
        'pandas',
        'numpy',
        'plotly',
        'openpyxl',
        'requests'
    ]
    
    try:
        import streamlit
        import pandas
        import numpy
        import plotly
        import openpyxl
        import requests
        
        print("✅ All required packages are installed:")
        print(f"  - Streamlit: {streamlit.__version__}")
        print(f"  - Pandas: {pandas.__version__}")
        print(f"  - Plotly: {plotly.__version__}")
        print(f"  - OpenAI/Requests: {requests.__version__}")
        
        return True
    except ImportError as e:
        print(f"❌ Missing package: {e}")
        return False

def get_api_key():
    """Get OpenAI API key from user"""
    print_header("🔑 OpenAI API Key (Optional)")
    
    print("To use AI features, you need an OpenAI API key.")
    print("Get one from: https://platform.openai.com/account/api-keys")
    print("\nNote: You can add this later in the app's sidebar settings.")
    
    api_key = input("\nEnter your OpenAI API key (or press Enter to skip): ").strip()
    
    if api_key:
        print("✅ API key saved (you'll enter it in the app)")
        return api_key
    else:
        print("⚠️  Skipped. You can add it in the app later.")
        return None

def run_streamlit_app():
    """Run the Streamlit application"""
    print_header("🚀 Starting Application")
    
    print("Launching Streamlit app...")
    print("The app will open at: http://localhost:8501")
    print("\nTo stop the app, press Ctrl+C in this terminal.\n")
    
    try:
        subprocess.run([sys.executable, "-m", "streamlit", "run", "app.py"])
    except KeyboardInterrupt:
        print("\n\n✅ App stopped.")
    except Exception as e:
        print(f"❌ Error running app: {e}")

def show_next_steps():
    """Show next steps"""
    print_header("📋 Next Steps")
    
    print("""
1. UPLOAD DATA
   - Prepare an Excel file with columns:
     Fund Name | Invested Value | Current Value | Month
   - Use the sample_portfolio.xlsx as reference

2. CONFIGURE LLM
   - Open app sidebar (top-left menu)
   - Go to "🤖 LLM Settings"
   - Enter your OpenAI API key
   - Click "Test Connection"

3. ANALYZE
   - Upload your portfolio Excel file
   - View visualizations and metrics
   - Click "🔮 Generate AI Analysis"
   - Export results as Excel/CSV

4. CUSTOMIZE (Optional)
   - Edit modules to customize categories
   - Change analysis prompts
   - Add new visualizations

📚 Full Documentation: See SETUP_GUIDE.md
📖 README: See README.md for overview
    """)

def main():
    """Main setup flow"""
    print("""
    
╔════════════════════════════════════════════════════════════════════════════╗
║                                                                            ║
║      📊 Mutual Fund Portfolio Analyzer - Quick Start Setup 🚀             ║
║                                                                            ║
║      A Streamlit tool to analyze your MF investments with AI!             ║
║                                                                            ║
╚════════════════════════════════════════════════════════════════════════════╝
    """)
    
    # Step 1: Check Python version
    if not check_python_version():
        print("❌ Setup failed: Python 3.8+ required")
        sys.exit(1)
    
    # Step 2: Check/Create virtual environment
    venv_exists = check_venv()
    
    if not venv_exists:
        print("Virtual environment not found. Creating one...")
        if not create_venv():
            print("❌ Setup failed: Could not create virtual environment")
            sys.exit(1)
        
        # Instruct user to activate
        if not activate_venv_instructions():
            print("❌ Setup failed: Virtual environment not activated")
            sys.exit(1)
    
    # Step 3: Install requirements
    if not install_requirements():
        print("❌ Setup failed: Could not install dependencies")
        sys.exit(1)
    
    # Step 4: Verify installation
    if not verify_installation():
        print("⚠️  Some packages may be missing")
    
    # Step 5: Get API key (optional)
    get_api_key()
    
    # Step 6: Show next steps
    show_next_steps()
    
    # Step 7: Ask if user wants to run app
    run_now = input("\n✓ Ready to start the app? (yes/no): ").strip().lower()
    
    if run_now in ['yes', 'y', '']:
        run_streamlit_app()
    else:
        print("\n✅ Setup complete! Run 'streamlit run app.py' to start the app.")

if __name__ == "__main__":
    main()
