"""Main entry point for the Intelligent Agents System"""

import argparse
import subprocess
import sys
from pathlib import Path
import os

def run_streamlit():
    """Run the Streamlit application"""
    # Backwards-compatible defaults
    return run_streamlit_with_options(port=8501, address="localhost", open_browser=True)


def run_streamlit_with_options(port: int = 8501, address: str = "localhost", open_browser: bool = True) -> bool:
    """Run the Streamlit application with provided options"""
    ui_path = Path(__file__).parent / "ui" / "streamlit_app.py"

    # Make sure the UI file exists before attempting to run Streamlit
    if not ui_path.exists():
        print(f"Streamlit app not found at: {ui_path}")
        print("Make sure the file exists at 'ui/streamlit_app.py' relative to this script")
        return False

    headless_flag = "true" if not open_browser else "false"

    try:
        subprocess.run([
            sys.executable, "-m", "streamlit", "run", str(ui_path),
            "--server.port", str(port),
            "--server.address", address,
            "--server.headless", headless_flag,
            "--theme.base", "light"
        ], check=True)
    except subprocess.CalledProcessError as e:
        print(f"Error running Streamlit: {e}")
        return False
    except FileNotFoundError:
        print("Streamlit not found. Please install it with: pip install streamlit")
        return False

    return True
    

def run_fastapi():
    """Run the FastAPI application"""
    print("FastAPI interface is not yet implemented.")
    print("Please use the Streamlit interface: python main.py --interface streamlit")
    return False

def install_dependencies():
    """Install required dependencies"""
    requirements_file = Path(__file__).parent / "requirements.txt"
    
    if not requirements_file.exists():
        print("Requirements file not found!")
        return False
    
    try:
        subprocess.run([
            sys.executable, "-m", "pip", "install", "-r", str(requirements_file)
        ], check=True)
        print("Dependencies installed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"Error installing dependencies: {e}")
        return False

def setup_directories():
    """Create necessary directories"""
    directories = [
        "uploads",
        "outputs", 
        "logs"
    ]
    
    base_path = Path(__file__).parent
    
    for directory in directories:
        dir_path = base_path / directory
        dir_path.mkdir(exist_ok=True)
        print(f"Created directory: {dir_path}")

def validate_environment():
    """Validate the environment setup"""
    print("Validating environment...")
    
    # Check Python version
    python_version = sys.version_info
    if python_version.major < 3 or (python_version.major == 3 and python_version.minor < 8):
        print("ERROR: Python 3.8 or higher is required")
        return False
    
    print(f"✓ Python version: {python_version.major}.{python_version.minor}.{python_version.micro}")
    
    # Check required packages
    required_packages = [
        "streamlit",
        "pandas",
        "numpy",
        "openai",
        "pydantic"
    ]
    
    missing_packages = []
    for package in required_packages:
        try:
            __import__(package)
            print(f"✓ {package} is installed")
        except ImportError:
            missing_packages.append(package)
            print(f"✗ {package} is missing")
    
    if missing_packages:
        print(f"\nMissing packages: {', '.join(missing_packages)}")
        print("Run: python main.py --setup to install dependencies")
        return False
    
    print("\n✓ Environment validation passed!")
    return True

def show_welcome_message():
    """Show welcome message and instructions"""
    print("""
    🤖 Intelligent Multi-Agent System
    ==================================
    
    Data Analysis, Visualization, Documentation & Coding Assistant
    Powered by Azure OpenAI GPT-4o
    
    Author: MiniMax Agent
    
    Quick Start:
    1. Configure your Azure OpenAI credentials in the web interface
    2. Upload your datasets (CSV, Excel, JSON)
    3. Select analysis type and run
    4. Get insights, recommendations, and visualizations
    
    Features:
    • Data Analysis & Reporting Dashboard Narration
    • Data Storytelling (Coming Soon)
    • BRD, FRD, and SRS Generation (Coming Soon)
    • Gap Analysis (Coming Soon)
    
    The application will open in your browser at http://localhost:8501
    """)

def main():
    """Main entry point"""
    parser = argparse.ArgumentParser(
        description="Intelligent Multi-Agent System for Data Analysis and Documentation"
    )
    
    parser.add_argument(
        "--interface",
        choices=["streamlit", "fastapi"],
        default="streamlit",
        help="Choose the interface to run (default: streamlit)"
    )
    
    parser.add_argument(
        "--setup",
        action="store_true",
        help="Install dependencies and setup environment"
    )
    
    parser.add_argument(
        "--validate",
        action="store_true", 
        help="Validate environment setup"
    )
    
    parser.add_argument(
        "--no-browser",
        action="store_true",
        help="Don't open browser automatically"
    )

    parser.add_argument(
        "--port",
        type=int,
        default=8501,
        help="Port for the Streamlit server (default: 8501)"
    )

    parser.add_argument(
        "--address",
        type=str,
        default="localhost",
        help="Address for the Streamlit server (default: localhost)"
    )
    
    args = parser.parse_args()
    
    # Setup mode
    if args.setup:
        print("Setting up Intelligent Agents System...")
        setup_directories()
        if install_dependencies():
            print("\n✓ Setup completed successfully!")
            print("Run 'python main.py' to start the application")
        else:
            print("\n✗ Setup failed!")
        return
    
    # Validation mode
    if args.validate:
        validate_environment()
        return
    
    # Show welcome message
    show_welcome_message()
    
    # Setup directories
    setup_directories()
    
    # Validate environment
    if not validate_environment():
        print("\nEnvironment validation failed. Please run: python main.py --setup")
        return
    
    # Run the specified interface
    if args.interface == "streamlit":
        print("Starting Streamlit interface...")
        run_streamlit_with_options(port=args.port, address=args.address, open_browser=(not args.no_browser))
    elif args.interface == "fastapi":
        print("Starting FastAPI interface...")
        run_fastapi()

if __name__ == "__main__":
    main()
