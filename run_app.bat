@echo off
echo 🍳 CookBook RAG - Starting Application...
echo.

REM Check if Python is available
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Python not found. Please install Python 3.8+ and add it to PATH
    echo.
    echo Download Python from: https://www.python.org/downloads/
    pause
    exit /b 1
)

echo ✅ Python found
echo.

REM Check if virtual environment exists
if not exist "venv" (
    echo 📦 Creating virtual environment...
    python -m venv venv
)

REM Activate virtual environment
echo 🔧 Activating virtual environment...
call venv\Scripts\activate.bat

REM Install dependencies
echo 📚 Installing dependencies...
pip install -r requirements.txt

REM Check if .env file exists
if not exist ".env" (
    echo.
    echo ⚠️  .env file not found!
    echo Please create a .env file with your Gemini API key:
    echo GEMINI_API_KEY=your_api_key_here
    echo.
    echo You can get an API key from: https://makersuite.google.com/app/apikey
    pause
)

REM Start the application
echo.
echo 🚀 Starting CookBook RAG application...
echo Open your browser and go to: http://localhost:8000
echo Press Ctrl+C to stop the server
echo.
python main.py

pause
