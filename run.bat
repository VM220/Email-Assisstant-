@echo off
echo ========================================
echo Email Productivity Agent
echo ========================================
echo.

REM Check if .env file exists
if not exist ".env" (
    echo ERROR: .env file not found!
    echo.
    echo Please create .env file with your Groq API key:
    echo 1. Get free key at: https://console.groq.com
    echo 2. Create .env file with:
    echo    LLM_PROVIDER=groq
    echo    GROQ_API_KEY=your_key_here
    echo.
    pause
    exit /b 1
)

REM Check if API key is set in .env
findstr /C:"GROQ_API_KEY=your_groq_api_key_here" .env >nul
if %ERRORLEVEL% EQU 0 (
    echo WARNING: Please update your Groq API key in .env file!
    echo.
    echo Current .env has placeholder key.
    echo Get your FREE key at: https://console.groq.com
    echo.
    pause
)

echo Starting Email Productivity Agent...
echo.
echo The app will open in your browser at:
echo http://localhost:8501
echo.
echo Press Ctrl+C to stop the server
echo ========================================
echo.

python -m streamlit run app.py
