@echo off
echo ========================================
echo  Restarting ModelMate Backend Server
echo ========================================
echo.

echo [1/3] Stopping existing backend server...
taskkill /F /IM python.exe /FI "WINDOWTITLE eq *app:app*" 2>nul
taskkill /F /IM python.exe /FI "WINDOWTITLE eq *Backend*" 2>nul
timeout /t 2 /nobreak >nul
echo Done!
echo.

echo [2/3] Starting backend server...
cd python-backend
start "ModelMate Backend" cmd /k "python app.py"
echo Done!
echo.

echo [3/3] Waiting for server to start...
timeout /t 3 /nobreak >nul
echo.

echo ========================================
echo  Backend Server Restarted!
echo ========================================
echo.
echo Server should be running at: http://localhost:8000
echo.
echo Check the new window titled "ModelMate Backend"
echo.
echo Press any key to close this window...
pause >nul
