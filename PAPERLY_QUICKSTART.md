# Paperly Quick Start Guide

## 🚀 Get Started in 3 Steps

### Step 1: Start the Backend
```bash
cd python-backend
uvicorn app:app --reload
```

The backend should start at `http://localhost:8000`

### Step 2: Start the Frontend
```bash
cd frontend
npm run dev
```

The frontend should start at `http://localhost:5173`

### Step 3: Access Paperly
1. Login to ModelMate
2. Click the **"Paperly"** button in the dashboard header
3. Start analyzing papers!

---

## 📖 Using Paperly

### Option 1: Search ArXiv 🔍

1. Go to **"Search ArXiv"** tab
2. Enter keywords (e.g., "machine learning", "neural networks")
3. Click **Search**
4. Browse results
5. Click **Download** on any paper
6. Optionally analyze immediately after download

### Option 2: Upload Your Own PDF 📤

1. Go to **"Upload & Analyze"** tab
2. Click to select a PDF file or drag-and-drop
3. Click **"Analyze Paper"**
4. Wait for analysis to complete (usually 10-30 seconds)
5. View results in **"Analysis"** tab

### Option 3: View Library 📚

1. Go to **"My Library"** tab
2. See all your analyzed papers
3. Click eye icon to view analysis
4. Click trash icon to delete

### Option 4: Compare Papers 🔄

1. Analyze at least 2 papers first
2. Go to **"Compare"** tab or click **"Compare Papers"** button
3. View complexity rankings
4. See technology overlaps
5. Read AI-generated recommendations

---

## 🎯 What You Get from Analysis

Every paper analysis includes:

### 📋 Basic Info
- **Title**: Auto-extracted paper title
- **Domain**: Research area (AI, ML, NLP, CV, etc.)
- **Complexity**: Difficulty level (Beginner → Expert)
- **Word Count**: Total words in paper

### 🧠 Detailed Analysis
- **Summary**: 3-sentence extractive summary
- **Key Concepts**: Top 15 important topics
- **Technologies**: Tools and frameworks mentioned
- **Methodologies**: Research methods used
- **Applications**: Real-world use cases

---

## 💡 Pro Tips

### For Best Results
1. **Use clear search terms**: Be specific (e.g., "deep learning image classification" vs "AI")
2. **Check paper quality**: ArXiv papers vary in quality
3. **Analyze recent papers**: Newer papers have modern tech stacks
4. **Compare similar papers**: Compare papers in same domain for better insights

### Performance Tips
1. **Smaller PDFs analyze faster**: < 5MB is ideal
2. **Clear old analyses**: Delete unused papers from library
3. **One analysis at a time**: Wait for completion before starting another

### Troubleshooting
- **PDF won't analyze?**: Check if it's text-based (not scanned images)
- **Search not working?**: Verify backend is running
- **Slow analysis?**: Large papers take longer (30-60 seconds)

---

## 📊 Example Workflow

### Research Paper Implementation Flow

```
1. Search ArXiv for "sentiment analysis"
   ↓
2. Download top 3 relevant papers
   ↓
3. Analyze each paper
   ↓
4. Compare all 3 papers
   ↓
5. Review recommendations
   ↓
6. Start with easiest paper (lowest complexity)
   ↓
7. Use identified technologies for implementation
```

---

## 🎨 UI Overview

### Home Tab
- Welcome card with features
- Quick action buttons
- Statistics dashboard

### Search Tab
- Search input field
- Results list with metadata
- Download and view buttons

### Upload Tab
- Drag-and-drop zone
- File selector
- Analyze button

### Library Tab
- List of analyzed papers
- Domain and complexity badges
- View and delete actions

### Analysis Tab
- Complete paper analysis
- Organized in cards
- Color-coded information

### Compare Tab
- Complexity rankings
- Common technologies/concepts
- Recommendations and conclusions

---

## 🔧 Common Issues & Fixes

### Issue: "Failed to analyze paper"
**Causes**:
- PDF is image-based (scanned)
- PDF is corrupted
- Backend is down

**Fix**:
1. Try a different PDF
2. Check backend logs
3. Restart backend server

### Issue: "Search returns no results"
**Causes**:
- Too specific query
- ArXiv connection issue
- Backend not running

**Fix**:
1. Use broader search terms
2. Check internet connection
3. Verify backend status

### Issue: "Analysis takes too long"
**Causes**:
- Very large PDF (>10MB)
- Slow system performance

**Fix**:
- Wait patiently (max 60 seconds)
- Try smaller PDF
- Restart application

---

## 📦 Dependencies

### Frontend
Already installed with ModelMate:
- React
- Tailwind CSS
- shadcn/ui components

### Backend
Paperly-specific packages:
```bash
pip install PyPDF2 pdfplumber nltk feedparser requests
```

### NLTK Data (One-time download)
```bash
python -c "import nltk; nltk.download('punkt'); nltk.download('stopwords'); nltk.download('averaged_perceptron_tagger')"
```

---

## 🎓 Use Cases

### For Students
- **Research papers**: Understand complex papers quickly
- **Project ideas**: Find implementation-ready projects
- **Technology stack**: Identify tools used in research

### For Developers
- **Implementation guidance**: See how papers translate to code
- **Tech discovery**: Find new frameworks and libraries
- **Complexity assessment**: Choose appropriate projects

### For Researchers
- **Literature review**: Quickly analyze multiple papers
- **Comparison**: Find gaps in research
- **Trend analysis**: See common technologies

---

## 🚦 Status Indicators

### Paper Analysis Status
- 🟢 **Green Badge**: Successfully analyzed
- 🔵 **Blue Badge**: Domain identified
- 🟡 **Yellow Badge**: Complexity assessed
- ⏱️ **Clock Icon**: Analysis date/time

### Comparison Status
- 📊 **Rankings**: Papers sorted by complexity
- 🔗 **Overlap Count**: Number of papers sharing tech/concepts
- ⭐ **Recommendation**: Suggested implementation order

---

## 🎉 Next Steps

After analyzing papers:

1. **Export Analysis** (Coming soon)
   - Save as PDF report
   - Share with team

2. **Create Project** (Future feature)
   - Auto-generate project structure
   - Link to ModelMate projects

3. **Track Progress** (Future feature)
   - Mark implementation status
   - Add notes and comments

---

## 📞 Need Help?

1. Check `PAPERLY_INTEGRATION.md` for detailed documentation
2. Review backend logs in `python-backend/logs/`
3. Ensure all dependencies are installed
4. Verify backend is running on port 8000

---

**Happy Analyzing! 🎓✨**

Start with simple papers and work your way up to complex research!
