"""
Kaggle-specific setup utilities for running the project in Kaggle Notebooks.
Handles Kaggle Secrets integration and environment setup.
"""

import os
from typing import Optional

def setup_kaggle_environment():
    """
    Set up the environment for running in Kaggle Notebooks.
    This function handles Kaggle Secrets integration.
    """
    try:
        from kaggle_secrets import UserSecretsClient
        
        # Initialize the Kaggle secrets client
        user_secrets = UserSecretsClient()
        
        # Get Groq API key from Kaggle Secrets
        try:
            groq_api_key = user_secrets.get_secret("GROQ_API_KEY")
            os.environ["GROQ_API_KEY"] = groq_api_key
            print("✅ GROQ_API_KEY loaded from Kaggle Secrets")
        except:
            print("❌ GROQ_API_KEY not found in Kaggle Secrets")
            print("Please add it via Add-ons -> Secrets")
            return False
        
        # Get Ngrok authtoken from Kaggle Secrets (optional)
        try:
            ngrok_token = user_secrets.get_secret("NGROK_AUTHTOKEN")
            os.environ["NGROK_AUTHTOKEN"] = ngrok_token
            print("✅ NGROK_AUTHTOKEN loaded from Kaggle Secrets")
        except:
            print("ℹ️  NGROK_AUTHTOKEN not found in Kaggle Secrets (optional)")
        
        return True
        
    except ImportError:
        print("❌ Kaggle Secrets not available. This script is designed for Kaggle Notebooks.")
        return False

def install_dependencies():
    """
    Install required dependencies in Kaggle environment.
    """
    import subprocess
    import sys
    
    packages = [
        "langchain-groq",
        "langchain", 
        "pandas",
        "fastapi",
        "uvicorn",
        "python-multipart",
        "pyngrok",
        "nest-asyncio",
        "python-dotenv"
    ]
    
    print("Installing required packages...")
    
    for package in packages:
        try:
            subprocess.check_call([
                sys.executable, "-m", "pip", "install", "-q", package
            ])
            print(f"✅ Installed {package}")
        except subprocess.CalledProcessError as e:
            print(f"❌ Failed to install {package}: {e}")

def setup_kaggle_notebook():
    """
    Complete setup for Kaggle Notebook environment.
    """
    print("Setting up Kaggle Notebook environment...")
    print("=" * 50)
    
    # Install dependencies
    install_dependencies()
    
    # Set up environment variables
    if setup_kaggle_environment():
        print("\n✅ Kaggle environment setup completed successfully!")
        print("\nNext steps:")
        print("1. Ensure 'Internet' is enabled in Notebook Settings")
        print("2. Run the main application code")
        return True
    else:
        print("\n❌ Kaggle environment setup failed!")
        return False

if __name__ == "__main__":
    setup_kaggle_notebook()
