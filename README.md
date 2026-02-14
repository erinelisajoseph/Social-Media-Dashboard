# Social Media Engagement Analytics Dashboard
## Complete Setup and Installation Guide

---

## 📋 Table of Contents
1. [Project Overview](#project-overview)
2. [System Requirements](#system-requirements)
3. [Installation Steps](#installation-steps)
4. [Running the Dashboard](#running-the-dashboard)
5. [Features Guide](#features-guide)
6. [Data Structure](#data-structure)
7. [Troubleshooting](#troubleshooting)
8. [Project Structure](#project-structure)

---

## 🎯 Project Overview

This project implements an interactive analytics dashboard for social media engagement metrics across Facebook, Instagram, and Twitter. The dashboard provides real-time insights through interactive visualizations, comparative analytics, and exportable reports.

### Key Features:
- ✅ Multi-platform analysis (Facebook, Instagram, Twitter)
- ✅ Interactive filters (platform, content type, sentiment, date range)
- ✅ Real-time visualization updates
- ✅ Comprehensive engagement metrics (likes, comments, shares)
- ✅ Temporal analysis (hourly, daily, monthly patterns)
- ✅ Sentiment analysis
- ✅ Content type performance comparison
- ✅ Statistical analysis and correlations
- ✅ Data export functionality
- ✅ Beautiful, professional UI with Plotly charts

---

## 💻 System Requirements

### Minimum Requirements:
- **Operating System**: Windows 10/11, macOS 10.14+, or Linux
- **Python**: Version 3.8 or higher
- **RAM**: 4 GB minimum (8 GB recommended)
- **Disk Space**: 500 MB free space
- **Browser**: Chrome, Firefox, Safari, or Edge (latest version)

### Recommended Specifications:
- **Python**: 3.10 or 3.11
- **RAM**: 8 GB or more
- **Internet Connection**: For initial package installation

---

## 🔧 Installation Steps

### Step 1: Install Python
If you don't have Python installed:

**Windows:**
1. Download from https://www.python.org/downloads/
2. Run installer
3. ✅ CHECK "Add Python to PATH"
4. Click "Install Now"

**macOS:**
```bash
brew install python3
```

**Linux (Ubuntu/Debian):**
```bash
sudo apt update
sudo apt install python3 python3-pip
```

### Step 2: Verify Python Installation
Open terminal/command prompt and run:
```bash
python --version
# or
python3 --version
```

You should see: `Python 3.x.x`

### Step 3: Create Project Directory
```bash
# Create and navigate to project folder
mkdir social_media_dashboard
cd social_media_dashboard
```

### Step 4: Create Virtual Environment (Recommended)
```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate

# macOS/Linux:
source venv/bin/activate
```

### Step 5: Install Required Packages
Create a file named `requirements.txt` with this content:
```
streamlit==1.29.0
pandas==2.1.4
plotly==5.18.0
numpy==1.26.2
scipy==1.11.4
scikit-learn==1.3.2
```

Install packages:
```bash
pip install -r requirements.txt
```

**Alternative (install individually):**
```bash
pip install streamlit pandas plotly numpy scipy scikit-learn
```

### Step 6: Download Project Files
Place these files in your project directory:
- `social_media_dashboard.py` (main dashboard)
- `data_analysis.py` (analysis script)
- `social_media_engagement1.csv` (your data file)

---

## 🚀 Running the Dashboard

### Method 1: Using Streamlit (Recommended)
```bash
# Navigate to project directory
cd social_media_dashboard

# Run the dashboard
streamlit run social_media_dashboard.py
```

The dashboard will automatically open in your browser at:
- **Local URL**: http://localhost:8501
- **Network URL**: http://192.168.x.x:8501 (for accessing from other devices)

### Method 2: Running Data Analysis
To run the comprehensive data analysis:
```bash
python data_analysis.py
```

This generates:
- Console output with detailed statistics
- `processed_social_media_data.csv` (processed data with calculated metrics)
- `analysis_report.txt` (full text report)

---

## 📊 Features Guide

### 1. **Interactive Filters (Sidebar)**

**Platform Filter:**
- Select specific platform (Facebook, Instagram, Twitter)
- Or view "All" platforms combined

**Post Type Filter:**
- image, video, carousel, text, poll
- Filter to analyze specific content types

**Sentiment Filter:**
- positive, negative, neutral
- Analyze sentiment impact on engagement

**Day Filter:**
- Filter by day of week
- Identify best posting days

**Date Range Filter:**
- Select custom date ranges
- Focus on specific time periods

### 2. **Key Performance Indicators (KPIs)**

Top section displays 5 key metrics:
- **Total Posts**: Number of posts in filtered dataset
- **Total Likes**: Cumulative likes with average
- **Total Comments**: Total comments with average
- **Total Shares**: Total shares with average
- **Total Engagement**: Sum of all interactions

### 3. **Engagement Trends Over Time**
- Line chart showing daily trends
- Separate lines for likes, comments, shares
- Interactive hover for detailed values
- Zoom and pan capabilities

### 4. **Platform Distribution**
- Donut chart showing engagement share by platform
- Color-coded (Facebook: blue, Instagram: pink, Twitter: light blue)
- Click legend to show/hide platforms

### 5. **Performance by Post Type**
- Grouped bar chart comparing content types
- Shows average likes, comments, shares
- Identifies most effective content formats

### 6. **Sentiment Analysis**
- Bar chart showing engagement by sentiment
- Color-coded (positive: green, neutral: orange, negative: red)
- Reveals sentiment impact on engagement

### 7. **Best Posting Hours**
- Bar chart showing average engagement by hour
- Color gradient indicating performance
- Helps optimize posting schedule

### 8. **Performance by Day of Week**
- Bar chart for each day
- Identifies best days for posting
- Ordered Monday through Sunday

### 9. **Engagement Heatmap**
- 2D heatmap: hour vs. day of week
- Color intensity shows engagement level
- Identifies optimal posting times

### 10. **Top Performing Posts**
- Table of 10 highest engagement posts
- Shows post ID, platform, type, engagement, sentiment
- Sortable columns

### 11. **Cross-Platform Comparison**
Three tabs:
- **By Metrics**: Compare likes, comments, shares across platforms
- **By Post Type**: See which content works best on each platform
- **By Sentiment**: Analyze sentiment effectiveness by platform

### 12. **Statistical Summary**
- Descriptive statistics (mean, median, std, min, max)
- Correlation matrix showing metric relationships
- Identifies data patterns

### 13. **Data Export**
- Download filtered data as CSV
- Download summary statistics
- Timestamped file names

---

## 📁 Data Structure

### Input Data Format (social_media_engagement1.csv)

Required columns:
```
post_id          : Unique identifier (integer)
platform         : Facebook, Instagram, or Twitter
post_type        : image, video, carousel, text, or poll
post_time        : Datetime (e.g., "8/17/2023 14:45")
likes            : Number of likes (integer)
comments         : Number of comments (integer)
shares           : Number of shares (integer)
post_day         : Day of week (Monday-Sunday)
sentiment_score  : positive, negative, or neutral
```

### Calculated Metrics
The dashboard automatically calculates:
- `total_engagement` = likes + comments + shares
- `engagement_rate` = Normalized engagement percentage
- `interaction_ratio` = (comments + shares) / likes
- `virality_score` = shares / likes × 100
- `comment_rate` = comments / total_engagement × 100
- `share_rate` = shares / total_engagement × 100

---

## 🔍 Troubleshooting

### Issue: "streamlit: command not found"
**Solution:**
```bash
# Ensure you're in virtual environment
# Reinstall streamlit
pip install --upgrade streamlit
```

### Issue: "Module not found" errors
**Solution:**
```bash
# Install missing package
pip install [package_name]

# Or reinstall all requirements
pip install -r requirements.txt
```

### Issue: Dashboard doesn't open in browser
**Solution:**
1. Check terminal for the URL
2. Manually open: http://localhost:8501
3. Check firewall settings
4. Try different port:
   ```bash
   streamlit run social_media_dashboard.py --server.port 8502
   ```

### Issue: "FileNotFoundError" for CSV
**Solution:**
1. Ensure CSV file is in the correct location
2. Update file path in code:
   ```python
   df = pd.read_csv('path/to/your/social_media_engagement1.csv')
   ```

### Issue: Plots not displaying
**Solution:**
1. Clear browser cache
2. Update Plotly:
   ```bash
   pip install --upgrade plotly
   ```
3. Try different browser

### Issue: Slow performance
**Solution:**
1. Reduce date range using filters
2. Filter to specific platform
3. Increase available RAM
4. Close other applications

---

## 📂 Project Structure

```
social_media_dashboard/
│
├── social_media_dashboard.py      # Main dashboard application
├── data_analysis.py               # Data analysis script
├── social_media_engagement1.csv   # Input data
├── requirements.txt               # Python dependencies
├── README.md                      # This file
│
├── outputs/                       # Generated files
│   ├── processed_social_media_data.csv
│   ├── analysis_report.txt
│   └── exported_data_YYYYMMDD.csv
│
└── venv/                         # Virtual environment (not in git)
```

---

## 🎨 Customization Tips

### Change Color Scheme
Edit the color values in `social_media_dashboard.py`:
```python
# Platform colors
'Facebook': '#3b5998',    # Change to your preference
'Instagram': '#E1306C',
'Twitter': '#00acee'
```

### Add New Metrics
In `data_analysis.py`, add calculations:
```python
df['your_metric'] = # your calculation
```

### Modify Filters
Add new filters in sidebar section:
```python
selected_filter = st.sidebar.selectbox("Filter Name", options)
```

---

## 📝 Usage Examples

### Example 1: Analyze Instagram Performance
1. Select "Instagram" from Platform filter
2. View engagement trends
3. Check best posting times
4. Export Instagram-specific data

### Example 2: Compare Content Types
1. Keep all platforms selected
2. View "Performance by Post Type" chart
3. Switch to "Cross-Platform Comparison" → "By Post Type"
4. Identify best-performing content

### Example 3: Find Optimal Posting Time
1. View "Best Posting Hours" chart
2. Check "Engagement Heatmap"
3. Note highest engagement hours
4. Cross-reference with day of week

### Example 4: Sentiment Analysis
1. View "Sentiment Analysis" chart
2. Filter by sentiment to see details
3. Compare sentiment performance across platforms
4. Adjust content strategy accordingly

---

## 🆘 Support and Documentation

### Additional Resources:
- **Streamlit Docs**: https://docs.streamlit.io
- **Plotly Docs**: https://plotly.com/python/
- **Pandas Docs**: https://pandas.pydata.org/docs/

### Getting Help:
1. Check error messages carefully
2. Review troubleshooting section
3. Verify all requirements are installed
4. Check data file format

---

## 🔄 Updates and Maintenance

### Updating Packages:
```bash
pip install --upgrade streamlit pandas plotly numpy
```

### Backing Up Data:
Regularly backup your CSV files:
```bash
cp social_media_engagement1.csv backup_$(date +%Y%m%d).csv
```

---

## ✅ Quick Start Checklist

- [ ] Python 3.8+ installed
- [ ] Virtual environment created
- [ ] All packages installed (`pip install -r requirements.txt`)
- [ ] CSV data file in project directory
- [ ] File paths updated in code (if necessary)
- [ ] Dashboard runs without errors
- [ ] Browser displays dashboard correctly
- [ ] All visualizations loading properly

---

## 🎓 Learning Outcomes

By completing this project, you will:
- ✅ Understand social media engagement metrics
- ✅ Master data visualization with Plotly
- ✅ Build interactive dashboards with Streamlit
- ✅ Perform statistical analysis with Pandas
- ✅ Implement data filtering and processing
- ✅ Create professional analytics reports
- ✅ Develop practical data science skills

---

## 📄 License

This project is created for educational purposes.

---

**Project Created**: February 2026  
**Last Updated**: February 2026  
**Version**: 1.0.0

---

*For additional help or questions, refer to the project documentation or troubleshooting guide.*
