# 🧠 Research Paper Analyzer - Terminal Edition

**Lightweight NLP-based research paper analyzer that runs entirely in your terminal**

✅ **100% Free** - No API keys or tokens required  
✅ **Lightweight** - Minimal RAM usage (~500MB)  
✅ **Offline** - Works without internet (after initial setup)  
✅ **Terminal-based** - No web interface needed  
✅ **Fast** - Analyzes papers in seconds

---

## 🚀 Features

- **PDF Parsing**: Extract text from research papers automatically
- **NLP Analysis**: Uses free NLTK library for text analysis
- **Domain Detection**: Automatically identifies research domain (ML, NLP, CV, etc.)
- **Key Concept Extraction**: Finds important topics and technologies
- **Project Planning**: Generates implementation roadmap
- **Report Generation**: Creates detailed text reports

---

## 📋 Installation

### 1. Install Python Requirements

```bash
pip install -r requirements.txt
```

This installs only 2 lightweight libraries:
- `PyPDF2` - PDF text extraction (~2MB)
- `pdfplumber` - Alternative PDF parser (~5MB)  
- `nltk` - Natural Language Processing (~10MB)

**Total size: ~17MB** (minimal RAM: 200-500MB)

### 2. Download NLTK Data (One-time)

The program will automatically download NLTK data on first run, or you can manually run:

```bash
python -c "import nltk; nltk.download('punkt'); nltk.download('stopwords'); nltk.download('averaged_perceptron_tagger')"
```

---

## 🎯 Usage

### Run the Analyzer

```bash
python main.py
```

### Workflow

1. **Search Paper**: Choose a PDF file from your uploads folder or enter a file path
2. **Parsing**: The tool automatically extracts text from PDF
3. **Analysis**: NLP analyzes the paper (takes 30-60 seconds)
4. **Results**: View comprehensive analysis in terminal
5. **Report**: Detailed report saved to `reports/` folder

### Example Session

```
==================================================================
  🧠 RESEARCH PAPER ANALYZER - Terminal Edition
  Lightweight NLP Analysis without API Keys
==================================================================

📄 PAPER SEARCH
------------------------------------------------------------------

Options:
1. Enter PDF file path
2. Choose from uploads folder
3. Exit

Select option (1-3): 2

📁 Available PDF files:
1. machine_learning_paper.pdf (2456.3 KB)
2. nlp_research.pdf (1823.7 KB)

Select file (1-2): 1

📖 Analyzing: machine_learning_paper.pdf
------------------------------------------------------------------

[1/4] 📄 Extracting text from PDF...
✓ Extracted 45823 characters

[2/4] 🧠 Analyzing paper with NLP (this may take a minute)...
✓ Analysis complete

[3/4] 📋 Generating project implementation plan...
✓ Project plan generated

[4/4] 💾 Saving results...
✓ Report saved to: reports/machine_learning_paper_report_20251030_143527.txt
```

---

## 📂 Project Structure

```
research-analyzer/
├── main.py                      # Main terminal application
├── nlp_analyzer.py             # Lightweight NLP analyzer (NLTK)
├── simple_project_planner.py   # Project plan generator
├── pdf_processor.py            # PDF text extraction
├── requirements.txt            # Minimal dependencies
├── README.md                   # This file
├── uploads/                    # Place your PDF files here
├── reports/                    # Generated reports saved here
└── outputs/                    # Additional outputs
```

---

## 🔧 How It Works

### 1. **PDF Parsing**
- Uses `PyPDF2` and `pdfplumber` to extract text
- Handles complex PDF layouts
- Cleans and normalizes extracted text

### 2. **NLP Analysis** (FREE - No API)
- **NLTK** for tokenization and text processing
- **Keyword extraction** using frequency analysis
- **Domain detection** via keyword matching
- **Complexity assessment** based on vocabulary
- **Summarization** using extractive methods

### 3. **Project Planning**
- Generates implementation phases
- Recommends tech stack
- Creates task breakdowns
- Provides quick-start guide

---

## 💡 What You Get

### Analysis Output:
- ✅ Paper title and domain
- ✅ Complexity level (Beginner/Intermediate/Advanced/Expert)
- ✅ Brief summary (3-sentence extractive summary)
- ✅ Key concepts (15 most important topics)
- ✅ Technologies mentioned (tools, frameworks, libraries)
- ✅ Research methodologies
- ✅ Potential applications

### Project Plan:
- ✅ 5-phase implementation roadmap
- ✅ Duration estimates for each phase
- ✅ Detailed task lists
- ✅ Recommended tech stack
- ✅ Quick-start guide (step-by-step)
- ✅ Team size recommendations

---

## 📊 Example Output

```
==================================================================
  📊 ANALYSIS RESULTS
==================================================================

📑 PAPER OVERVIEW
------------------------------------------------------------------
Title:      Deep Learning for Natural Language Processing
Domain:     Natural Language Processing
Complexity: Advanced

📝 BRIEF SUMMARY
------------------------------------------------------------------
This paper presents a novel approach to text classification using
transformer-based models. We demonstrate state-of-the-art results
on multiple benchmark datasets. The proposed method achieves 95%
accuracy while reducing training time by 40%.

🔑 KEY CONCEPTS
------------------------------------------------------------------
 1. Deep Learning
 2. Natural Language Processing
 3. Transformer Models
 4. Text Classification
 5. Bert
 6. Attention Mechanism
 7. Neural Networks
 8. Word Embeddings
 9. Transfer Learning
10. Model Training

⚙️ TECHNOLOGIES & TOOLS
------------------------------------------------------------------
  • Python
  • PyTorch
  • Transformers
  • NLTK
  • NumPy
  • Pandas

💡 POTENTIAL APPLICATIONS
------------------------------------------------------------------
  • Text Analysis
  • Sentiment Analysis
  • Automated Classification
  • Natural Language Understanding
  • Data Mining
```

---

## 🎛️ Customization

### Analyze Specific Domain

The analyzer automatically detects these domains:
- Machine Learning
- Natural Language Processing  
- Computer Vision
- General Computer Science

### Adjust Analysis Depth

Edit `nlp_analyzer.py`:
```python
# Line 74: Limit text size for faster processing
text = text[:50000]  # Change to [:20000] for faster, [:100000] for more thorough
```

---

## ⚡ Performance Tips

### For Faster Analysis:
1. Use smaller PDF files (< 50 pages)
2. Reduce text limit in `nlp_analyzer.py`
3. Skip optional libraries (spaCy, transformers)

### For Better Results:
1. Install optional libraries (uncomment in requirements.txt)
2. Use higher text limits
3. Increase keyword extraction depth

---

## 🆚 Comparison: Old vs New

| Feature | Old Version | New Version |
|---------|-------------|-------------|
| **Interface** | Streamlit Web UI | Terminal |
| **API Required** | Yes (Together.AI) | No |
| **API Cost** | $$ (paid) | Free |
| **RAM Usage** | 2-4GB | 200-500MB |
| **Install Size** | ~500MB | ~20MB |
| **Dependencies** | 9 packages | 3 packages |
| **Internet** | Required | Optional* |
| **Speed** | Slow (API calls) | Fast (local) |

*Internet only needed for initial NLTK download

---

## 🔮 Future Enhancements (Optional)

### Install for Better Results:
```bash
# Advanced NLP (larger models, better accuracy)
pip install spacy
python -m spacy download en_core_web_sm

# Transformers (state-of-the-art NLP)
pip install transformers sentence-transformers

# Note: These increase RAM to ~2GB but improve quality
```

---

## 🐛 Troubleshooting

### PDF Text Extraction Fails
- **Problem**: Empty or garbled text
- **Solution**: PDF might be scanned images. Use OCR tool first.

### NLTK Download Error
- **Problem**: NLTK data download fails
- **Solution**: Manual download:
  ```bash
  python -c "import nltk; nltk.download('all')"
  ```

### Low-Quality Analysis
- **Problem**: Generic or incorrect results
- **Solution**: 
  1. Ensure PDF has readable text
  2. Try longer text limits
  3. Install optional libraries (spaCy)

---

## 📄 License

Free to use for research and educational purposes.

---

## 🤝 Contributing

Feel free to improve the NLP analysis or add new features!

---

## ✨ Key Benefits

✅ **No API Keys** - Completely free, no sign-ups  
✅ **Privacy** - All analysis happens locally  
✅ **Offline** - Works without internet  
✅ **Fast** - No network latency  
✅ **Lightweight** - Minimal system resources  
✅ **Terminal** - Works on any system (Windows/Mac/Linux)

---

**Happy Researching! 🚀**
