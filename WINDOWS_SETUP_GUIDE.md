# 🪟 WINDOWS SETUP GUIDE
## Social Media Engagement Analytics Dashboard

---

## ⚠️ IMPORTANT: File Organization

**Step 1: Create a Project Folder**

1. Create a new folder on your Desktop called `SocialMediaDashboard`
2. Put ALL downloaded files in this ONE folder:
   ```
   SocialMediaDashboard/
   ├── social_media_dashboard.py
   ├── data_analysis.py
   ├── social_media_engagement1.csv  ⭐ MUST BE HERE!
   ├── requirements.txt
   └── (other files)
   ```

3. **CRITICAL**: The CSV file MUST be in the SAME folder as the Python scripts!

---

## 🚀 Step-by-Step Setup (Windows)

### Step 1: Install Python

1. Go to https://www.python.org/downloads/
2. Download Python 3.10 or 3.11 (NOT 3.12)
3. **IMPORTANT**: During installation, CHECK ✅ "Add Python to PATH"
4. Click "Install Now"

### Step 2: Verify Python Installation

1. Press `Windows Key + R`
2. Type `cmd` and press Enter
3. In the black window (Command Prompt), type:
   ```
   python --version
   ```
4. You should see: `Python 3.10.x` or similar

### Step 3: Navigate to Your Project Folder

In Command Prompt:
```cmd
cd Desktop\SocialMediaDashboard
```

Or if on OneDrive:
```cmd
cd "C:\Users\YourName\OneDrive\Desktop\SocialMediaDashboard"
```

**Tip**: You can also:
1. Open the folder in File Explorer
2. Click in the address bar
3. Type `cmd` and press Enter
   → Command Prompt opens in that folder!

### Step 4: Install Required Packages

```cmd
pip install streamlit pandas plotly numpy scipy scikit-learn
```

Wait for installation to complete (may take 2-3 minutes)

### Step 5: Verify Files Are in Place

```cmd
dir
```

You should see:
- social_media_dashboard.py
- social_media_engagement1.csv ⭐ IMPORTANT!
- Other files...

### Step 6: Run the Dashboard

```cmd
streamlit run social_media_dashboard.py
```

### Step 7: View in Browser

- Browser should open automatically
- If not, open browser and go to: http://localhost:8501

---

## ❌ TROUBLESHOOTING COMMON ERRORS

### Error: "FileNotFoundError: social_media_engagement1.csv"

**Problem**: CSV file is not in the same folder as the Python script

**Solution**:
1. Check that `social_media_engagement1.csv` is in the same folder as `social_media_dashboard.py`
2. Use this command to verify:
   ```cmd
   dir *.csv
   ```
3. You should see the CSV file listed

**If file is missing**:
- Re-download the CSV file
- Move it to your project folder
- Make sure filename is exactly: `social_media_engagement1.csv` (no spaces, correct extension)

### Error: "python is not recognized"

**Problem**: Python not added to PATH

**Solution**:
1. Reinstall Python
2. Make sure to check ✅ "Add Python to PATH"
3. Or manually add Python to PATH (Google: "add python to path windows")

### Error: "No module named 'streamlit'"

**Problem**: Packages not installed

**Solution**:
```cmd
pip install streamlit pandas plotly numpy scipy scikit-learn
```

### Error: "Access Denied" or "Permission Error"

**Problem**: Running in protected folder (like OneDrive sync folder)

**Solution**:
1. Create folder directly on Desktop (not in OneDrive)
2. Or run Command Prompt as Administrator:
   - Right-click Command Prompt
   - Select "Run as Administrator"

### Error: Port 8501 already in use

**Problem**: Dashboard already running

**Solution**:
1. Press `Ctrl + C` in Command Prompt to stop
2. Or close all Command Prompt windows
3. Run again

---

## 📁 CORRECT FOLDER STRUCTURE

```
C:\Users\YourName\Desktop\SocialMediaDashboard\
│
├── 📄 social_media_dashboard.py       ← Main dashboard
├── 📄 data_analysis.py                ← Analysis script
├── 📊 social_media_engagement1.csv    ⭐ YOUR DATA FILE
├── 📄 requirements.txt
├── 📄 README.md
├── 📄 QUICK_START.md
├── 📄 PROJECT_REPORT_OUTLINE.md
└── 📄 PROJECT_SUMMARY.md
```

**All files should be at the SAME LEVEL (same folder)!**

---

## 🎯 TESTING YOUR SETUP

### Quick Test Commands

```cmd
# 1. Check Python
python --version

# 2. Check current directory
cd

# 3. List files in folder
dir

# 4. Check if CSV exists
dir social_media_engagement1.csv

# 5. Test Python can read CSV
python -c "import pandas as pd; df=pd.read_csv('social_media_engagement1.csv'); print('✓ CSV loaded successfully!'); print(f'Rows: {len(df)}')"
```

If last command works, you're ready to run the dashboard!

---

## 🚀 RUNNING THE DASHBOARD

### Option 1: Command Prompt (Recommended)

```cmd
cd Desktop\SocialMediaDashboard
streamlit run social_media_dashboard.py
```

### Option 2: Create a Batch File

1. Right-click in folder → New → Text Document
2. Name it: `run_dashboard.bat`
3. Edit it and add:
   ```batch
   @echo off
   streamlit run social_media_dashboard.py
   pause
   ```
4. Double-click `run_dashboard.bat` to start dashboard

### Option 3: VS Code (if you have it)

1. Open folder in VS Code
2. Open `social_media_dashboard.py`
3. Press `Ctrl + \`` (backtick) to open terminal
4. Run: `streamlit run social_media_dashboard.py`

---

## 📊 USING THE DASHBOARD

Once the dashboard opens in your browser:

### 1. Check KPI Cards at Top
- Should show numbers for posts, likes, comments, shares

### 2. Use Filters in Sidebar (Left)
- Try changing Platform to "Instagram"
- Change Post Type to "video"
- Watch the charts update automatically!

### 3. Explore Visualizations
- Scroll through different charts
- Hover over charts for details
- Click legend items to show/hide data

### 4. Export Data
- Scroll to bottom
- Click "Download Filtered Data (CSV)"
- File saves to your Downloads folder

---

## 🖥️ RUNNING DATA ANALYSIS

For the detailed text report:

```cmd
python data_analysis.py
```

This creates:
- `processed_social_media_data.csv` - Enhanced data
- Console output with statistics

To save console output to file:
```cmd
python data_analysis.py > my_analysis_report.txt
```

---

## 📸 TAKING SCREENSHOTS FOR REPORT

### Method 1: Snipping Tool
1. Press `Windows Key + Shift + S`
2. Select area to capture
3. Paste in Word/PowerPoint

### Method 2: Full Screen
1. Press `PrtScn` (Print Screen)
2. Paste in Paint or Word

### What to Screenshot:
1. Dashboard home page with KPIs
2. Engagement trends chart
3. Platform distribution donut chart
4. Post type performance bars
5. Sentiment analysis
6. Best posting hours
7. Engagement heatmap
8. Top posts table
9. Cross-platform comparison (3 tabs)
10. Statistical summary

---

## 🎓 FOR YOUR REPORT

### Running the Dashboard for Screenshots:

1. **Clear Filters First**
   - Set all filters to "All"
   - Take overview screenshots

2. **Apply Specific Filters**
   - Filter to Instagram only
   - Take platform-specific screenshots

3. **Export Data**
   - Download filtered data
   - Include in appendix

4. **Run Analysis**
   - Execute `data_analysis.py`
   - Save output for report findings

---

## ⚡ QUICK REFERENCE COMMANDS

```cmd
# Navigate to project folder
cd Desktop\SocialMediaDashboard

# Install packages (one time only)
pip install streamlit pandas plotly numpy scipy scikit-learn

# Run dashboard
streamlit run social_media_dashboard.py

# Run analysis
python data_analysis.py

# Stop dashboard
Ctrl + C

# Check if CSV exists
dir social_media_engagement1.csv
```

---

## 🆘 STILL HAVING ISSUES?

### Checklist:
- [ ] Python 3.10 or 3.11 installed
- [ ] Python added to PATH
- [ ] All files in SAME folder
- [ ] CSV file named exactly `social_media_engagement1.csv`
- [ ] Packages installed (streamlit, pandas, etc.)
- [ ] Running command from correct folder
- [ ] No OneDrive sync conflicts

### If CSV file won't load:
1. Open the CSV in Excel or Notepad to verify it's valid
2. Make sure filename has no extra spaces
3. Check file extension is `.csv` not `.csv.txt`
4. Try renaming file: right-click → Rename → `social_media_engagement1.csv`

### Get File Path:
Right-click CSV file → Properties → Copy the path
Should be like: `C:\Users\YourName\Desktop\SocialMediaDashboard\social_media_engagement1.csv`

---

## 🎉 SUCCESS INDICATORS

You'll know it's working when:
- ✅ Command prompt shows "You can now view your Streamlit app in your browser"
- ✅ Browser opens automatically to localhost:8501
- ✅ Dashboard displays with charts and numbers
- ✅ Filters change the data when clicked
- ✅ No error messages in red

---

## 📞 FINAL TIPS

1. **Always run from the correct folder** - use `cd` command
2. **Keep all files together** - same folder, same level
3. **Use Command Prompt, not PowerShell** - easier for beginners
4. **Close dashboard properly** - use Ctrl+C in Command Prompt
5. **Screenshot while it's working** - for your report!

---

**You've got this! Follow these steps carefully and your dashboard will work perfectly! 🚀**

---

*Last Updated: February 2026*
*Tested on: Windows 10 & Windows 11*
