# Download Directory Setup Guide

## 🎯 Overview

The system now uses a **custom PC directory** for all paper downloads. The `uploads` folder serves only as **history** for past analysis.

---

## 📁 Directory Structure

### Your PC Download Directory (Required)
- **Purpose**: Store all newly downloaded research papers
- **Setup**: You'll be asked to specify this when you start the program
- **Default**: `C:\Users\YourName\Downloads\ResearchPapers`
- **Custom**: You can choose any directory on your PC

### Uploads Folder (History Only)
- **Purpose**: View old papers from previous sessions
- **Location**: `research-analyzer/uploads/`
- **Use**: Option 4 in main menu - "View past analysis history"

---

## 🚀 How It Works

### 1. First Time Setup
When you run `python main.py`, you'll see:

```
📁 DOWNLOAD DIRECTORY SETUP
======================================================================
Papers will be downloaded to your PC directory.
The 'uploads' folder is only for viewing past analysis history.
======================================================================

Enter the directory path where you want to save downloaded papers:
Example: C:\Users\YourName\Documents\ResearchPapers
Or press Enter for default: C:\Users\YourName\Downloads\ResearchPapers

Directory path: _
```

**Options:**
- Press **Enter** → Uses `C:\Users\YourName\Downloads\ResearchPapers`
- Type **custom path** → Uses your specified directory
- If directory doesn't exist → Asks to create it

---

## 📋 Menu Options Explained

### Main Menu (6 Options)

```
📄 PAPER OPTIONS
----------------------------------------------------------------------
Options:
1. Download paper using R-Agent (saves to your PC directory)
2. Enter PDF file path manually
3. Choose from your PC download folder
4. View past analysis history (uploads folder)
5. Compare analyzed papers
6. Exit
```

#### Option 1: Download using R-Agent
- Search arXiv for papers
- Download directly to your PC directory
- Papers saved permanently on your computer

#### Option 2: Enter PDF path manually
- Provide full path to any PDF file
- Example: `C:\Users\YourName\Documents\MyPaper.pdf`

#### Option 3: Choose from PC download folder
- Shows all PDFs in your PC directory
- Select which one to analyze
- These are papers you downloaded via R-Agent

#### Option 4: View past history
- Shows PDFs in `uploads` folder
- Old papers from previous sessions
- Read-only history

#### Option 5: Compare papers
- Opens comparison menu (see below)

#### Option 6: Exit
- Close the program

---

## 🔍 Comparison Menu (4 Options)

When you select "Compare analyzed papers", you get:

```
🔍 Comparison Source:
1. Compare already analyzed papers (from current session)
2. Analyze new papers from your PC download folder
3. Analyze papers from history (uploads folder)
4. Cancel
```

### Option 1: Current Session Papers
- Compare papers you've already analyzed in this session
- Fast - no re-analysis needed
- Must have 2+ papers analyzed

### Option 2: PC Download Folder
- Shows all PDFs from your PC directory
- Select 2+ papers to analyze and compare
- Papers analyzed fresh, then compared

### Option 3: History (Uploads)
- Shows all PDFs from `uploads` folder
- Analyze old papers and compare them
- Useful for re-analyzing past research

### Option 4: Cancel
- Return to main menu

---

## 💡 Usage Examples

### Example 1: Download and Analyze
```
1. Run: python main.py
2. Setup: C:\Users\John\Documents\Papers
3. Select: Option 1 (Download using R-Agent)
4. Search: "deep learning transformers"
5. Download: Paper saved to C:\Users\John\Documents\Papers\
6. Analysis: Automatic after download
```

### Example 2: Compare Multiple Papers
```
1. Download 3 papers using R-Agent (Option 1)
2. Select: Option 5 (Compare analyzed papers)
3. Choose: Option 2 (Analyze from PC folder)
4. Select: 1,2,3 (compare all 3)
5. Result: Comparison report with recommendation
```

### Example 3: Use History
```
1. Select: Option 4 (View past history)
2. Choose: Old paper from uploads folder
3. Analyze: Re-run analysis on old paper
4. Compare: Add to current session for comparison
```

---

## 📊 Workflow Diagram

```
START
  ↓
Setup Download Directory (One-time)
  ↓
Main Menu
  ├─→ Download Paper (R-Agent) → Save to PC Directory → Analyze
  ├─→ Choose from PC Folder → Analyze
  ├─→ View History → Analyze old paper
  └─→ Compare Papers
       ├─→ Session papers (already analyzed)
       ├─→ PC folder papers (analyze first)
       └─→ History papers (analyze first)
```

---

## 🎯 Key Benefits

### ✅ Organized Storage
- All papers in one PC location
- No mixing with project files
- Easy to backup

### ✅ History Preserved
- Old papers stay in `uploads` for reference
- Can re-analyze anytime
- Comparison across time periods

### ✅ Flexible Comparison
- Compare current session papers (fast)
- Compare downloaded papers (fresh analysis)
- Compare historical papers (retrospective)

### ✅ No Duplication
- Papers downloaded once
- Stored permanently
- Re-use without re-downloading

---

## 📝 File Locations

| Type | Location | Purpose |
|------|----------|---------|
| Downloaded Papers | `C:\Users\YourName\Downloads\ResearchPapers\` | Your PC directory (customizable) |
| Past History | `research-analyzer/uploads/` | Old papers from previous sessions |
| Analysis Reports | `research-analyzer/reports/` | Generated analysis reports |
| Comparison Reports | `research-analyzer/reports/comparison_report_*.txt` | Comparison results |

---

## 🔧 Advanced Tips

### Change Download Directory
- Currently: Must restart program
- Future: Can be made persistent in config file

### Backup Papers
```bash
# Backup your PC directory
Copy-Item "C:\Users\YourName\Downloads\ResearchPapers\*" "D:\Backup\Papers\" -Recurse
```

### Move History to PC Directory
```bash
# Move old papers from uploads to PC directory
Copy-Item "uploads\*.pdf" "C:\Users\YourName\Downloads\ResearchPapers\"
```

---

## ❓ FAQ

**Q: Where are downloaded papers saved?**
A: In your custom PC directory (e.g., `C:\Users\YourName\Downloads\ResearchPapers\`)

**Q: What is the uploads folder for?**
A: Only for viewing old papers from previous sessions (history)

**Q: Can I compare papers from different locations?**
A: Yes! Use comparison menu to select from PC folder or history

**Q: Do I need to re-download papers?**
A: No, papers are saved permanently in your PC directory

**Q: How do I analyze an old paper again?**
A: Use Option 4 (View history) or Option 3 (PC folder) to select and re-analyze

---

## 🎓 Best Practices

1. **Organize by Topic**: Create subdirectories in your PC folder
   - `C:\Papers\MachineLearning\`
   - `C:\Papers\NLP\`
   - `C:\Papers\ComputerVision\`

2. **Regular Backups**: Backup your PC directory weekly

3. **Clean History**: Remove old PDFs from `uploads` folder periodically

4. **Batch Comparison**: Download multiple papers first, then compare all at once

5. **Keep Reports**: Save comparison reports for future reference

---

**Last Updated**: November 5, 2025
