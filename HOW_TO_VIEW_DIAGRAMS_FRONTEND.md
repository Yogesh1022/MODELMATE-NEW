# How to View Generated Diagrams in Frontend

**Complete Step-by-Step Guide**

---

## 🚀 Quick Start

### 1. Start the Servers

#### Backend Server
```bash
# Terminal 1
cd f:\MODELMATE_FRESH\MODELMATE-NEW\python-backend
python app.py
```

**Expected output:**
```
INFO:     Uvicorn running on http://localhost:8000
INFO:config.database:Successfully connected to MongoDB: sdlc_dashboard
```

#### Frontend Server
```bash
# Terminal 2
cd f:\MODELMATE_FRESH\MODELMATE-NEW\frontend
npm run dev
```

**Expected output:**
```
  VITE v5.x.x  ready in 500 ms

  ➜  Local:   http://localhost:5173/
  ➜  Network: use --host to expose
```

---

## 📍 Where to Find Diagrams

### **Main Dashboard Route**

Open your browser and navigate to:
```
http://localhost:5173/
```

---

## 🗺️ Navigation Path

### **Option 1: Direct Diagrams Tab**

1. **Go to Dashboard Homepage**
   - URL: `http://localhost:5173/`
   - You'll see the main dashboard with tabs

2. **Click on the Tabs at the Top**
   - You'll see: **Overview | Projects | Details | SDLC | Diagrams**
   
3. **First, Select a Project:**
   - Click **"Projects"** tab
   - Browse available projects
   - Click on any project card to select it

4. **Then, Click "Diagrams" Tab**
   - After selecting a project, the **"Diagrams"** tab becomes enabled
   - Click on it to open the diagram generation interface

---

### **Option 2: Via SDLC Timeline Button**

This is the workflow we implemented in your earlier request!

1. **Go to Dashboard** → `http://localhost:5173/`

2. **Select a Project** from the "Projects" tab

3. **Click "SDLC" Tab** to view the timeline

4. **Navigate Through SDLC Phases:**
   - Click "Next Phase" button repeatedly
   - Go through: Requirements → Design → Implementation → Testing → Deployment → Maintenance

5. **On the Last Phase (Maintenance):**
   - Instead of "Next Phase", you'll see a **"Generate Diagrams"** button
   - Click it to automatically navigate to the Diagrams tab

---

## 🎨 Diagram Generation Interface

Once you're in the **Diagrams** tab, here's what you'll see:

### **Page Layout**

```
┌─────────────────────────────────────────────────────────┐
│  📊 Project Diagrams                                     │
│  Generate and manage architecture diagrams               │
├─────────────────────────────────────────────────────────┤
│                                                           │
│  📁 Data Source Selection                                │
│  □ Use Dataset (JSON files)                             │
│  ✓ Use MongoDB Database ← Check this for your projects  │
│                                                           │
│  🔽 Select Project: [Dropdown]                           │
│  [Shows 16 MongoDB projects]                             │
│                                                           │
├─────────────────────────────────────────────────────────┤
│                                                           │
│  📋 Available Diagram Types                              │
│                                                           │
│  ┌─────────────────┐  ┌─────────────────┐              │
│  │ 🏗️ Class Diagram│  │ 🔄 Sequence      │              │
│  │ OOP architecture│  │ Interactions    │              │
│  │ [ Generate ]    │  │ [ Generate ]    │              │
│  └─────────────────┘  └─────────────────┘              │
│                                                           │
│  ┌─────────────────┐  ┌─────────────────┐              │
│  │ 👤 Use Case     │  │ 🗄️ ER Diagram   │              │
│  │ User features   │  │ Database schema │              │
│  │ [ Generate ]    │  │ [ Generate ]    │              │
│  └─────────────────┘  └─────────────────┘              │
│                                                           │
│  ┌─────────────────┐  ┌─────────────────┐              │
│  │ 📊 Flowchart    │  │ ⚡ Workflow     │              │
│  │ Process logic   │  │ Team work       │              │
│  │ [ Generate ]    │  │ [ Generate ]    │              │
│  └─────────────────┘  └─────────────────┘              │
│                                                           │
└─────────────────────────────────────────────────────────┘
```

---

## 🖱️ How to Generate and View Diagrams

### **Step-by-Step Process**

#### **Step 1: Select Data Source**

- **Uncheck** "Use Dataset" checkbox
- This tells the system to use **MongoDB** projects (your actual projects)
- The dropdown will now show your 16 MongoDB projects

#### **Step 2: Select Your Project**

- Click the **"Select Project"** dropdown
- You'll see all 16 projects from your MongoDB database
- Choose the project you want (e.g., "Unnamed Project")

#### **Step 3: Generate Diagrams**

You have **two options**:

##### **Option A: Generate Individual Diagrams** (Recommended)

1. **Click "Generate" on any diagram type card**
   - For example, click "Generate" on the "Class Diagram" card
   
2. **Watch the Loading Spinner**
   - The button will show a spinning loader
   - Takes about 2-3 seconds

3. **See the Results**
   - The card background turns **GREEN** ✅
   - A **checkmark** appears
   - The "Generate" button is replaced with:
     - **View** button (opens image in new tab)
     - **Edit** button (opens interactive editor)
     - **Download** button (saves PNG file)
     - **Regenerate** button (creates new version)

4. **Repeat for Other Diagrams**
   - Click "Generate" on other diagram types
   - Each generates independently

##### **Option B: Generate All at Once**

1. **Select Multiple Diagram Types**
   - Check the checkboxes next to the diagram types you want
   - For example, check: Class, Sequence, Use Case, ER

2. **Click "Generate Selected Diagrams"**
   - This button appears at the bottom
   - Generates all checked diagrams at once
   - Takes about 8-10 seconds for 4 diagrams

---

## 👀 Viewing the Generated Diagrams

### **Method 1: View in Results Section**

After generation, **scroll down** to see the "Generation Results" section:

```
┌─────────────────────────────────────────────────────────┐
│  ✅ Generation Results                                   │
│  4 of 4 diagrams generated successfully                  │
├─────────────────────────────────────────────────────────┤
│                                                           │
│  ✅ CLASS DIAGRAM                                        │
│  [Image Preview - 108.64 KB]                             │
│  [View] [Edit] [Download]                                │
│                                                           │
│  ✅ SEQUENCE DIAGRAM                                     │
│  [Image Preview - 62.41 KB]                              │
│  [View] [Edit] [Download]                                │
│                                                           │
│  ... and more diagrams                                   │
│                                                           │
└─────────────────────────────────────────────────────────┘
```

**Features:**
- ✅ **Image Preview** - See the diagram directly in the results
- ✅ **View Button** - Opens full-size PNG in new browser tab
- ✅ **Edit Button** - Opens interactive diagram editor
- ✅ **Download Button** - Downloads PNG to your computer

---

### **Method 2: View Button (New Tab)**

1. **Click the "View" button** on any generated diagram
2. **Opens in a new browser tab** with direct PNG image
3. **URL format:** `http://localhost:8000/api/diagrams/{project_id}/{type}/image`
4. **Right-click** to save, zoom, or print

**Example URL:**
```
http://localhost:8000/api/diagrams/68e29eaad40511f3bb3f2dc5/class/image
```

---

### **Method 3: Edit Button (Interactive Editor)**

1. **Click the "Edit" button** on any generated diagram
2. **Full-screen dialog opens** with DiagramViewer component
3. **Interactive features:**
   - 🖱️ **Drag nodes** around
   - 🔗 **Create connections** between nodes
   - ✏️ **Edit node labels**
   - 💾 **Save changes**
   - 📤 **Export to PNG**
   - 🔗 **Share diagram** with link

4. **Click outside or press ESC** to close

---

### **Method 4: Download Button**

1. **Click the "Download" button**
2. **PNG file downloads** to your Downloads folder
3. **Filename format:** `{project_id}_{diagram_type}_diagram.png`

**Example:**
```
68e29eaad40511f3bb3f2dc5_class_diagram.png
```

---

## 🎯 Visual Guide - Screenshot Locations

### **Dashboard Tab Bar**
```
[Overview] [Projects] [Details] [SDLC] [Diagrams] ← Click here!
                                          ^^^^^^^^
```

### **After Selecting Project**
```
[Overview] [Projects] [Details] [SDLC] [Diagrams]
                                          ^^^^^^^^
                                      (Now enabled!)
```

### **Diagram Card - Before Generation**
```
┌─────────────────────────┐
│ 🏗️ Class Diagram        │
│ Object-oriented system  │
│ architecture            │
│                         │
│ [ Generate ]            │ ← Click to generate
└─────────────────────────┘
```

### **Diagram Card - During Generation**
```
┌─────────────────────────┐
│ 🏗️ Class Diagram        │
│ Object-oriented system  │
│ architecture            │
│                         │
│ [ ⏳ Generating... ]    │ ← Loading spinner
└─────────────────────────┘
```

### **Diagram Card - After Generation**
```
┌─────────────────────────┐ GREEN BACKGROUND ✅
│ 🏗️ Class Diagram ✓     │
│ Object-oriented system  │
│ architecture            │
│                         │
│ [View] [Edit] [Download]│ ← Multiple actions
│ [Regenerate]            │
└─────────────────────────┘
```

---

## 🔍 Where Diagrams Are Stored

### **Backend Storage**

**Location on disk:**
```
f:\MODELMATE_FRESH\MODELMATE-NEW\python-backend\diagrams\
```

**Files created:**
```
diagrams/
├── 68e29eaad40511f3bb3f2dc5_class_diagram.png      (108 KB)
├── 68e29eaad40511f3bb3f2dc5_sequence_diagram.png   (62 KB)
├── 68e29eaad40511f3bb3f2dc5_usecase_diagram.png    (65 KB)
├── 68e29eaad40511f3bb3f2dc5_er_diagram.png         (41 KB)
├── 68e29eaad40511f3bb3f2dc5_flowchart_diagram.png  (50 KB)
└── 68e29eaad40511f3bb3f2dc5_workflow_diagram.png   (17 KB)
```

### **Frontend Access**

**API Endpoint:**
```
GET http://localhost:8000/api/diagrams/{project_id}/{diagram_type}/image
```

**Example:**
```
GET http://localhost:8000/api/diagrams/68e29eaad40511f3bb3f2dc5/class/image
```

**Response:**
- Content-Type: `image/png`
- Binary PNG data
- Direct image display in browser

---

## 📱 Mobile/Responsive View

The diagram interface is **fully responsive**:

- **Desktop:** All cards in a grid (2-3 columns)
- **Tablet:** 2 columns
- **Mobile:** 1 column (stacked)

All buttons and features work on mobile devices!

---

## ⚡ Quick Actions

### **View Diagram URLs Directly**

If you know your project ID, you can directly access diagrams:

```bash
# Class Diagram
http://localhost:8000/api/diagrams/YOUR_PROJECT_ID/class/image

# Sequence Diagram
http://localhost:8000/api/diagrams/YOUR_PROJECT_ID/sequence/image

# Use Case Diagram
http://localhost:8000/api/diagrams/YOUR_PROJECT_ID/usecase/image

# ER Diagram
http://localhost:8000/api/diagrams/YOUR_PROJECT_ID/er/image

# Flowchart
http://localhost:8000/api/diagrams/YOUR_PROJECT_ID/flowchart/image

# Workflow
http://localhost:8000/api/diagrams/YOUR_PROJECT_ID/workflow/image
```

---

## 🐛 Troubleshooting

### **Issue 1: "Diagrams" Tab is Disabled**

**Solution:**
1. Make sure you selected a project first
2. Go to "Projects" tab
3. Click on any project card
4. "Diagrams" tab will become enabled

---

### **Issue 2: Dropdown is Empty**

**Solution:**
1. Check if backend server is running (`http://localhost:8000`)
2. Check if MongoDB is running
3. Verify you unchecked "Use Dataset" to see MongoDB projects
4. Check browser console for errors (F12)

---

### **Issue 3: Image Not Displaying**

**Solution:**
1. Check if diagram was actually generated (look for checkmark)
2. Verify file exists: `f:\MODELMATE_FRESH\MODELMATE-NEW\python-backend\diagrams\`
3. Check API endpoint directly in browser
4. Clear browser cache (Ctrl+Shift+R)

---

### **Issue 4: "Generate" Button Does Nothing**

**Solution:**
1. Open browser console (F12) → Console tab
2. Look for error messages
3. Verify backend server is running
4. Check if project is selected
5. Try refreshing the page

---

## 🎥 Complete Workflow Example

### **From Start to Viewing Diagrams (5 minutes)**

1. **Start Servers** (2 min)
   ```bash
   python f:\MODELMATE_FRESH\MODELMATE-NEW\python-backend\app.py
   npm run dev --prefix f:\MODELMATE_FRESH\MODELMATE-NEW\frontend
   ```

2. **Open Browser** (10 sec)
   - Go to `http://localhost:5173/`

3. **Login** (10 sec)
   - Enter credentials
   - Click Login

4. **Select Project** (30 sec)
   - Click "Projects" tab
   - Browse projects
   - Click on a project card

5. **Go to Diagrams** (5 sec)
   - Click "Diagrams" tab

6. **Configure** (10 sec)
   - Uncheck "Use Dataset"
   - Select project from dropdown

7. **Generate** (2 min)
   - Click "Generate" on Class Diagram
   - Wait 2-3 seconds
   - Click "Generate" on other diagrams

8. **View** (30 sec)
   - Scroll down to see results
   - Click "View" to open in new tab
   - Click "Edit" to open interactive editor
   - Click "Download" to save PNG

**Total Time:** ~5 minutes for complete workflow!

---

## 🎨 UI Component Breakdown

### **Components Involved**

1. **Dashboard.jsx** - Main container with tabs
2. **DiagramGeneration.jsx** - Diagram generation interface
3. **DiagramViewer.jsx** - Interactive diagram editor (Edit mode)
4. **SDLCTimeline.jsx** - SDLC phases with "Generate Diagrams" button

### **State Flow**

```
User selects project
    ↓
Dashboard stores selectedProject
    ↓
"Diagrams" tab becomes enabled
    ↓
User clicks "Diagrams" tab
    ↓
DiagramGeneration component loads
    ↓
Fetches MongoDB projects
    ↓
User selects project from dropdown
    ↓
User clicks "Generate" on diagram type
    ↓
API call to backend
    ↓
Backend generates PNG image
    ↓
Response with file path
    ↓
Frontend displays image + buttons
    ↓
User can View/Edit/Download
```

---

## 📊 Diagram Types Available

| Diagram Type | Icon | Description | Typical Use |
|-------------|------|-------------|-------------|
| **Class Diagram** | 🏗️ | Object-oriented architecture | System design, OOP structure |
| **Sequence Diagram** | 🔄 | Time-ordered interactions | API flows, user workflows |
| **Use Case Diagram** | 👤 | User interactions | Feature planning, requirements |
| **ER Diagram** | 🗄️ | Database schema | Data modeling, DB design |
| **Flowchart** | 📊 | Process logic flow | Algorithm design, workflows |
| **Workflow Diagram** | ⚡ | Team collaboration | Team processes, swimlanes |

---

## ✅ Summary

### **To View Generated Diagrams:**

1. ✅ Open `http://localhost:5173/`
2. ✅ Select a project (Projects tab)
3. ✅ Click **"Diagrams"** tab
4. ✅ Select MongoDB project from dropdown
5. ✅ Click **"Generate"** on any diagram type
6. ✅ View results in:
   - Image preview (scroll down)
   - New tab (click View)
   - Interactive editor (click Edit)
   - Downloaded file (click Download)

### **Multiple Ways to Access:**

- 🎯 **Direct:** Dashboard → Diagrams tab
- 🎯 **Via SDLC:** Dashboard → SDLC tab → "Generate Diagrams" button
- 🎯 **API:** Direct URL access to images

### **All Diagrams Stored In:**

```
Backend: f:\MODELMATE_FRESH\MODELMATE-NEW\python-backend\diagrams\
Frontend: Accessed via API endpoint
Browser: Can view/download directly
```

---

**You're all set! Your diagrams are ready to view! 🎉**
