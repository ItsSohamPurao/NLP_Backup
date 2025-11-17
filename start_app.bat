@echo off
echo ========================================
echo    NLP LEARNER - FULL STACK STARTUP
echo ========================================
echo.

REM Store the current directory
set ROOT_DIR=%cd%

REM Check and activate virtual environment
if exist venv\Scripts\activate.bat (
    echo [1/4] Activating virtual environment...
    call venv\Scripts\activate.bat
) else (
    echo [1/4] Virtual environment not found! Creating one...
    python -m venv venv
    call venv\Scripts\activate.bat
    echo Installing backend requirements...
    pip install -r backend\requirements.txt
)

echo.
echo [2/4] Starting Backend Server...
echo --------------------------------
REM Start backend in a new window
start "NLP Backend - Port 8000" cmd /k "cd /d "%ROOT_DIR%" && call venv\Scripts\activate.bat && cd backend && python -m uvicorn app.main:app --reload --port 8000"

REM Wait a bit for backend to start
timeout /t 3 /nobreak >nul

echo.
echo [3/4] Starting Frontend Server...
echo ---------------------------------
REM Start frontend in a new window
start "NLP Frontend - Port 5173" cmd /k "cd /d "%ROOT_DIR%\frontend\web" && npm run dev"

REM Wait for servers to initialize
timeout /t 5 /nobreak >nul

echo.
echo [4/4] All Services Started!
echo ===========================
echo.
echo Backend:  http://localhost:8000
echo Frontend: http://localhost:5173
echo API Docs: http://localhost:8000/docs
echo.
echo Opening browser...
start http://localhost:5173

echo.
echo Press any key to stop all services and exit...
pause >nul

REM Kill the servers when user presses a key
echo.
echo Stopping all services...
taskkill /FI "WindowTitle eq NLP Backend - Port 8000*" /T /F 2>nul
taskkill /FI "WindowTitle eq NLP Frontend - Port 5173*" /T /F 2>nul

echo All services stopped.
pause