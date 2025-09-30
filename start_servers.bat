@echo off
echo Starting Authentication System...
echo.

echo 1. Starting Backend Server...
cd /d "e:\FRESH_MM\MODELMATE\complete_project\python-backend"
start "Backend Server" cmd /k "python app.py"

echo 2. Waiting for backend to start...
timeout /t 3 /nobreak > nul

echo 3. Starting Frontend Server...
cd /d "e:\FRESH_MM\MODELMATE\complete_project\frontend"
start "Frontend Server" cmd /k "npm run dev"

echo 4. Waiting for frontend to start...
timeout /t 5 /nobreak > nul

echo 5. Opening test page...
start "" "e:\FRESH_MM\MODELMATE\complete_project\test_signup_navigation.html"

echo.
echo Servers are starting in separate windows.
echo - Backend: http://localhost:8000
echo - Frontend: http://localhost:5173
echo - API Docs: http://localhost:8000/docs
echo.
echo To test signup navigation:
echo 1. Go to http://localhost:5173/login
echo 2. Click the "Sign Up" button
echo 3. It should navigate to http://localhost:5173/signup
echo.
pause