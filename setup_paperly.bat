@echo off
echo ============================================
echo Paperly Setup Script
echo Setting up Research Paper Analyzer
echo ============================================
echo.

REM Check if Python is installed
python --version > nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8+ from https://www.python.org/
    pause
    exit /b 1
)

echo [1/4] Python detected
python --version
echo.

REM Navigate to paperly directory
cd python-backend\paperly

echo [2/4] Installing Paperly dependencies...
pip install PyPDF2 pdfplumber nltk feedparser requests
echo.

echo [3/4] Downloading NLTK data (this may take a minute)...
python -c "import nltk; nltk.download('punkt'); nltk.download('punkt_tab'); nltk.download('stopwords'); nltk.download('averaged_perceptron_tagger'); print('NLTK data downloaded successfully!')"
echo.

echo [4/4] Creating necessary directories...
if not exist "uploads" mkdir uploads
if not exist "reports" mkdir reports
if not exist "outputs" mkdir outputs
echo Directories created
echo.

echo ============================================
echo Paperly Setup Complete!
echo ============================================
echo.
echo Next steps:
echo 1. Start the backend: cd python-backend ^&^& uvicorn app:app --reload
echo 2. Start the frontend: cd frontend ^&^& npm run dev
echo 3. Login to ModelMate
echo 4. Click "Paperly" in the dashboard
echo.
echo For more information, see PAPERLY_QUICKSTART.md
echo ============================================
pause
