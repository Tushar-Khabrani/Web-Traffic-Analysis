# 🌐 Web Traffic Analysis

End-to-end web traffic data cleaning, analysis, and visualization using **Python** — uncovering user behavior patterns, traffic source trends, and website performance insights.

---

## 📁 Project Structure

    web-traffic-analysis/
    ├── graphs/               (8 visualizations)
    ├── analysis.py
    ├── generate_reports.py
    ├── dashboard_summary.json
    ├── project_report.md
    └── README.md

---

## 📊 Key Metrics

| Metric | Value |
|--------|-------|
| Total Sessions | 2,006 |
| Total Fields | 21 |
| Avg Session Duration | ~105 seconds |
| Overall Bounce Rate | ~44.4% |
| Peak Day | Friday |
| Peak Hour | 14:00 |
| Peak Month | August 2022 |

---

## 📈 Analysis Performed

- Cleaned and preprocessed raw dataset (2,006 sessions, 21 fields) using **Pandas** — handled missing values, parsed timestamps, removed duplicates, normalized columns
- Engineered time-based features (Date, Month, Weekday, Hour) for temporal trend analysis
- Identified peak traffic window — **Fridays at 14:00** — for targeted content scheduling
- Ranked top landing pages by visit volume:

| Page | Visits |
|------|--------|
| /contact | 427 |
| /blog | 417 |
| /home | 400 |
| /products | 384 |
| /about | 378 |

- Attributed traffic across 5 sources:

| Source | Visits |
|--------|--------|
| Social Media | 415 |
| Direct | 413 |
| Referral | 407 |
| Organic Search | 397 |
| Paid Search | 374 |

- Built **8 visualizations** — daily/monthly/weekly time-series, weekday × hour heatmap, top pages bar chart, session duration histogram, bounce rate chart

---

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| Python | Core analysis and scripting |
| Pandas | Data cleaning and preprocessing |
| NumPy | Numerical operations |
| Matplotlib & Seaborn | 8 charts and visualizations |

**Domain:** Digital Analytics · Web Analytics · Data Visualization

---

## 🤖 AI Integration
Applied AI-assisted scripting to accelerate plotting templates — all cleaning logic, labeling, and chart accuracy independently reviewed and customized.
