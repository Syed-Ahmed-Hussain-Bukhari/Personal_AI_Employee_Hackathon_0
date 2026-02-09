cat > setup.bat << 'EOF'
@echo off
echo 🤖 Personal AI Employee - Setup Script
echo =========================================
echo.

echo Checking Python version...
python --version
if %errorlevel% neq 0 (
    echo ❌ Python not found. Please install Python 3.10+
    exit /b 1
)
echo ✅ Python detected
echo.

echo Creating virtual environment...
python -m venv venv
echo ✅ Virtual environment created
echo.

echo Activating virtual environment...
call venv\Scripts\activate.bat
echo.

echo Installing dependencies...
python -m pip install --upgrade pip
pip install -r requirements.txt
echo ✅ Dependencies installed
echo.

echo Creating directory structure...
python -c "from config.settings import settings; settings.ensure_directories()"
echo ✅ Directories created
echo.

if not exist .env (
    echo ⚠️ .env file not found
    echo Creating .env template...
    (
        echo GEMINI_API_KEY=your_gemini_api_key_here
        echo DRY_RUN=true
        echo VAULT_PATH=./AI_Employee_Vault
        echo DROP_FOLDER=./drop_folder
        echo LOG_LEVEL=INFO
        echo LOG_FILE=./logs/ai_employee.log
        echo FILE_WATCHER_INTERVAL=30
        echo TASK_PROCESSOR_INTERVAL=60
        echo MONTHLY_REVENUE_TARGET=10000
        echo EXPENSE_ALERT_THRESHOLD=500
    ) > .env
    echo ✅ .env template created
    echo.
    echo ⚠️ IMPORTANT: Edit .env and add your Gemini API key!
) else (
    echo ✅ .env file exists
)
echo.

echo Creating test data...
python create_test_data.py
echo.

echo =========================================
echo ✅ Setup Complete!
echo =========================================
echo.
echo Next steps:
echo 1. Edit .env and add your GEMINI_API_KEY
echo 2. Run: python main.py --test
echo 3. Check: type AI_Employee_Vault\Dashboard.md
echo 4. Run full system: python main.py --continuous
echo.
echo For help: python main.py --help
echo.
pause
EOF