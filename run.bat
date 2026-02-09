@echo off
REM Quick run script for Windows

if "%1"=="" (
    echo Usage: run.bat [command]
    echo.
    echo Commands:
    echo   setup       - Initial setup and create test data
    echo   test        - Run single test cycle
    echo   start       - Run full system
    echo   watcher     - Run file watcher only
    echo   orchestrator - Run orchestrator only
    echo.
    exit /b
)

if "%1"=="setup" (
    echo 🚀 Running initial setup...
    call venv\Scripts\activate.bat
    python create_test_data.py
    echo.
    echo ✅ Setup complete! Now run: run.bat test
    goto :end
)

if "%1"=="test" (
    echo 🧪 Running test...
    call venv\Scripts\activate.bat
    python main.py --test
    goto :end
)

if "%1"=="start" (
    echo 🚀 Starting AI Employee...
    call venv\Scripts\activate.bat
    python main.py --continuous
    goto :end
)

if "%1"=="watcher" (
    echo 👀 Starting file watcher...
    call venv\Scripts\activate.bat
    python main.py --watcher
    goto :end
)

if "%1"=="orchestrator" (
    echo ⚙️ Starting orchestrator...
    call venv\Scripts\activate.bat
    python main.py --orchestrator
    goto :end
)

echo ❌ Unknown command: %1
echo Run without arguments to see usage.

:end