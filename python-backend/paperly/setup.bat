@echo off
REM Setup script for Research Paper Analyzer

echo ============================================================
echo   Research Paper Analyzer - Setup
echo ============================================================
echo.

echo [1/3] Installing Python packages...
pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo ERROR: Failed to install packages
    pause
    exit /b 1
)
echo.

echo [2/3] Downloading NLTK data...
python -c "import nltk; nltk.download('punkt_tab'); nltk.download('punkt'); nltk.download('stopwords'); nltk.download('averaged_perceptron_tagger'); nltk.download('maxent_ne_chunker'); nltk.download('words')"
if %errorlevel% neq 0 (
    echo ERROR: Failed to download NLTK data
    pause
    exit /b 1
)
echo.

echo [3/3] Running demo test...
python demo.py
echo.

echo ============================================================
echo   Setup Complete!
echo ============================================================
echo.
echo To analyze your research papers:
echo   1. Place PDF files in uploads/ folder
echo   2. Run: python main.py
echo.
pause
