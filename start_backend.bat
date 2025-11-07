@echo off
cd /d E:\FRESH_MM\MODELMATE\complete_project\python-backend
echo Starting SDLC Backend Server...
echo.
python -m uvicorn app:app --reload --host 127.0.0.1 --port 8000
pause
