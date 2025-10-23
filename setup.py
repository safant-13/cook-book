#!/usr/bin/env python3
"""
Setup script for CookBook RAG application
"""

import os
import subprocess
import sys

def run_command(command, description):
    """Run a command and handle errors"""
    print(f"🔄 {description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✅ {description} completed")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {description} failed: {e}")
        if e.stdout:
            print(f"Output: {e.stdout}")
        if e.stderr:
            print(f"Error: {e.stderr}")
        return False

def create_env_file():
    """Create .env file if it doesn't exist"""
    if not os.path.exists('.env'):
        print("📝 Creating .env file...")
        with open('.env', 'w') as f:
            f.write("GEMINI_API_KEY=your_gemini_api_key_here\n")
        print("✅ .env file created")
        print("⚠️  Please edit .env file and add your actual Gemini API key")
        return False
    else:
        print("✅ .env file already exists")
        return True

def main():
    print("🍳 CookBook RAG - Setup Script")
    print("=" * 40)
    
    # Check Python version
    if sys.version_info < (3, 8):
        print("❌ Python 3.8+ is required")
        sys.exit(1)
    
    print(f"✅ Python {sys.version.split()[0]} detected")
    
    # Install dependencies
    if not run_command("pip install -r requirements.txt", "Installing dependencies"):
        print("❌ Failed to install dependencies")
        sys.exit(1)
    
    # Create .env file
    env_ready = create_env_file()
    
    # Initialize recipe data
    if not run_command("python recipes_data.py", "Initializing recipe data"):
        print("❌ Failed to initialize recipe data")
        sys.exit(1)
    
    print("\n" + "=" * 40)
    print("🎉 Setup completed!")
    
    if not env_ready:
        print("\n⚠️  IMPORTANT: Please edit the .env file and add your Gemini API key")
        print("   Get your API key from: https://makersuite.google.com/app/apikey")
    
    print("\n🚀 To start the application:")
    print("   python main.py")
    print("   Then open: http://localhost:8000")

if __name__ == "__main__":
    main()
