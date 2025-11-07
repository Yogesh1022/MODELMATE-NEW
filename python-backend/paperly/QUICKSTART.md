# Quick Start Guide - Research Analyzer

## 🚀 How to Use

### 1. Place Your PDF Files
Put your research papers (PDF format) in the `uploads/` folder.

### 2. Run the Analyzer
```bash
python main.py
```

### 3. Follow the Prompts
- Select option 2 to choose from uploads folder
- Select your PDF file
- Wait for analysis (30-60 seconds)
- View results in terminal
- Check `reports/` folder for detailed report

## 📝 Example

```bash
# Run the analyzer
python main.py

# Select option 2 (Choose from uploads folder)
# Select your PDF number
# Wait for analysis
# View results!
```

## 💡 Tips

- First run will download NLTK data (one-time, ~50MB)
- Analysis takes 30-60 seconds depending on paper size
- Reports are saved in `reports/` folder with timestamp
- Works offline after initial setup

## 🔧 What Happens

1. **PDF Parsing** - Extracts all text from your PDF
2. **NLP Analysis** - Analyzes using NLTK (free, no API)
3. **Domain Detection** - Identifies research area (ML/NLP/CV)
4. **Concept Extraction** - Finds key topics and technologies
5. **Project Planning** - Creates implementation roadmap
6. **Report Generation** - Saves detailed analysis

## ✅ Requirements

- Python 3.8+
- ~20MB disk space
- ~200-500MB RAM
- Internet (first run only for NLTK download)

## 🎯 Output

You'll get:
- Paper summary
- Key concepts (top 15)
- Technologies mentioned
- Domain classification
- Complexity level
- 5-phase implementation plan
- Tech stack recommendations
- Quick-start guide

## 🆘 Troubleshooting

### NLTK Download Error
```bash
python -c "import nltk; nltk.download('punkt'); nltk.download('stopwords'); nltk.download('averaged_perceptron_tagger')"
```

### PDF Extraction Failed
- Ensure PDF has text (not scanned image)
- Try different PDF

### Analysis Too Generic
- Use larger research papers
- Papers with clear technical content work best

---

**Ready to analyze your research papers! 🧠**
