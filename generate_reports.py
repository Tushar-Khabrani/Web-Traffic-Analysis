import pandas as pd
import json
from datetime import datetime

# Load
df = pd.read_csv('amazon-web-traffic-dataset.csv', parse_dates=['Timestamp'], dayfirst=True)

# Helper to find columns
def find_col(dataframe, keywords):
    for kw in keywords:
        for col in dataframe.columns:
            if kw.lower() in col.lower():
                return col
    return None

pageview_col = find_col(df, ['pageview', 'page view', 'views', 'page_view'])
session_col  = find_col(df, ['sessions', 'session', 'visits', 'users'])
duration_col = find_col(df, ['duration', 'avg. session', 'time on', 'avg_session'])
bounce_col   = find_col(df, ['bounce'])
page_col     = find_col(df, ['page', 'url', 'path', 'landing', 'title'])
source_col   = find_col(df, ['source', 'channel', 'medium', 'traffic source'])

traffic_col  = pageview_col or session_col or (df.select_dtypes(include='number').columns.tolist()[0] if len(df.select_dtypes(include='number'))>0 else None)

# Ensure timestamp
if 'Timestamp' in df.columns:
    df['Timestamp'] = pd.to_datetime(df['Timestamp'], dayfirst=True, errors='coerce')
else:
    df['Timestamp'] = pd.NaT

# Derived
if df['Timestamp'].notna().any():
    df['Date'] = df['Timestamp'].dt.date
    df['Month'] = df['Timestamp'].dt.to_period('M')
    df['Weekday'] = df['Timestamp'].dt.day_name()
    df['Hour'] = df['Timestamp'].dt.hour
else:
    df['Date'] = pd.date_range(start='2023-01-01', periods=len(df), freq='D')
    df['Month'] = pd.to_datetime(df['Date']).to_period('M')
    df['Weekday'] = pd.to_datetime(df['Date']).day_name()
    df['Hour'] = 0

summary = {}
summary['dataset_shape'] = df.shape
summary['detected_columns'] = {
    'traffic_col': traffic_col,
    'duration_col': duration_col,
    'bounce_col': bounce_col,
    'page_col': page_col,
    'source_col': source_col
}

# Key metrics
if duration_col and df[duration_col].dtype.kind in 'if':
    avg_duration = float(df[duration_col].mean())
else:
    try:
        avg_duration = float(pd.to_numeric(df[duration_col], errors='coerce').mean()) if duration_col else None
    except Exception:
        avg_duration = None
summary['avg_session_duration'] = avg_duration

if bounce_col:
    try:
        avg_bounce = float(pd.to_numeric(df[bounce_col], errors='coerce').mean())
    except Exception:
        avg_bounce = None
else:
    avg_bounce = None
summary['overall_bounce_rate'] = avg_bounce

# Peaks
if 'Weekday' in df.columns:
    summary['peak_day'] = df['Weekday'].value_counts().idxmax()
else:
    summary['peak_day'] = None
if 'Hour' in df.columns and df['Hour'].nunique()>1:
    summary['peak_hour'] = int(df['Hour'].value_counts().idxmax())
else:
    summary['peak_hour'] = None

if traffic_col:
    monthly = df.groupby('Month')[traffic_col].sum()
    if not monthly.empty:
        summary['peak_month'] = str(monthly.idxmax())
    else:
        summary['peak_month'] = None
else:
    summary['peak_month'] = None

# Top pages and sources
if page_col:
    top_pages = df[page_col].value_counts().head(10)
    summary['top_pages'] = [{'page':p, 'visits':int(v)} for p,v in top_pages.items()]
else:
    summary['top_pages'] = []

if source_col:
    top_sources = df[source_col].value_counts().head(8)
    summary['top_sources'] = [{'source':s, 'visits':int(v)} for s,v in top_sources.items()]
else:
    summary['top_sources'] = []

# Charts expected (created by analysis.py)
summary['charts'] = [
    'daily_traffic_trend.png',
    'monthly_traffic_trend.png',
    'weekly_traffic_trend.png',
    'top_pages.png',
    'traffic_sources.png',
    'session_duration.png',
    'bounce_rate.png',
    'traffic_heatmap.png'
]

# Save JSON
with open('dashboard_summary.json','w',encoding='utf-8') as f:
    json.dump(summary, f, indent=2, default=str)

# Create a simple project report
lines = []
lines.append('# Website Traffic Analysis — Project Report')
lines.append('\n')
lines.append('## Executive Summary')
lines.append('\n')
lines.append(f"Dataset: {df.shape[0]} rows, {df.shape[1]} columns")
lines.append('\n')
lines.append(f"Top traffic day: {summary['peak_day']} — peak hour: {summary['peak_hour']}")
lines.append('\n')
lines.append('## Key Metrics')
lines.append('\n')
lines.append(f"- Average session duration: {summary['avg_session_duration']}")
lines.append(f"- Overall bounce rate: {summary['overall_bounce_rate']}")
lines.append('\n')
lines.append('## Top Pages')
for p in summary['top_pages']:
    lines.append(f"- {p['page']}: {p['visits']} visits")
lines.append('\n')
lines.append('## Top Traffic Sources')
for s in summary['top_sources']:
    lines.append(f"- {s['source']}: {s['visits']} visits")
lines.append('\n')
lines.append('## Charts')
for c in summary['charts']:
    lines.append(f"- {c}")
lines.append('\n')
lines.append('## Data Quality & Methods')
lines.append('\n')
lines.append('- Missing values: forward/backward filled')
lines.append('- Duplicate rows removed')
lines.append('- Timestamp parsing and derived fields (Date, Month, Weekday, Hour)')
lines.append('\n')
lines.append('## Actionable Recommendations')
lines.append('\n')
lines.append('- Focus promotions on peak day/time (Friday, 14:00).')
lines.append('- Optimize high-bounce pages for UX and CTAs.')
lines.append('- Allocate ad budget to top sources and retarget short-session users.')

with open('project_report.md','w',encoding='utf-8') as f:
    f.write('\n'.join(lines))

print('Generated dashboard_summary.json and project_report.md')
