#!/usr/bin/env python3
"""
Test script to verify the CookBook RAG application structure
"""

import os
import sys

def check_files():
    """Check if all required files exist"""
    required_files = [
        'main.py',
        'rag_pipeline.py', 
        'vector_store.py',
        'recipes_data.py',
        'config.py',
        'requirements.txt',
        'templates/index.html',
        'README.md'
    ]
    
    missing_files = []
    for file in required_files:
        if not os.path.exists(file):
            missing_files.append(file)
    
    if missing_files:
        print("❌ Missing files:")
        for file in missing_files:
            print(f"   - {file}")
        return False
    else:
        print("✅ All required files present")
        return True

def check_dependencies():
    """Check if required dependencies are available"""
    try:
        import fastapi
        import langchain
        import chromadb
        import sentence_transformers
        print("✅ All dependencies available")
        return True
    except ImportError as e:
        print(f"❌ Missing dependency: {e}")
        print("   Run: pip install -r requirements.txt")
        return False

def main():
    print("🍳 CookBook RAG - Application Structure Check")
    print("=" * 50)
    
    files_ok = check_files()
    deps_ok = check_dependencies()
    
    print("\n" + "=" * 50)
    if files_ok and deps_ok:
        print("🎉 Application is ready to run!")
        print("\nTo start the application:")
        print("1. Set your OpenAI API key in a .env file:")
        print("   OPENAI_API_KEY=your_api_key_here")
        print("2. Run: python main.py")
        print("3. Open: http://localhost:8000")
    else:
        print("⚠️  Please fix the issues above before running the application")

if __name__ == "__main__":
    main()
