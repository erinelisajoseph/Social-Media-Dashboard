"""
Social Media Engagement Analytics Dashboard
An interactive dashboard for analyzing social media engagement metrics
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import numpy as np
from datetime import datetime, timedelta
import warnings
warnings.filterwarnings('ignore')

# Page configuration
st.set_page_config(
    page_title="Social Media Analytics Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better UI
st.markdown("""
    <style>
    .main {
        padding: 0rem 1rem;
    }
    .stMetric {
        background-color: #f0f2f6;
        padding: 15px;
        border-radius: 10px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        color: #000000;  /* Add this line for black text */
    }
    .stMetric label {
        color: #000000 !important;  /* KPI label in black */
    }
    .stMetric [data-testid="stMetricValue"] {
        color: #000000 !important;  /* KPI value in black */
    }
    .stMetric [data-testid="stMetricDelta"] {
        color: #666666 !important;  /* KPI delta/subtitle in dark gray */
    }
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 20px;
        border-radius: 10px;
        color: white;
        text-align: center;
        margin: 10px 0;
    }
    h1 {
        color: #1f77b4;
        font-weight: 700;
    }
    h2, h3 {
        color: #2c3e50;
    }
    .reportview-container .main footer {
        display: none;
    }
    </style>
    """, unsafe_allow_html=True)
# Load data function with caching
@st.cache_data
def load_data():
    """Load and preprocess the social media engagement data"""
    # Try multiple possible file locations
    possible_paths = [
        'social_media_engagement1.csv',  # Same directory
        './social_media_engagement1.csv',  # Current directory
        '../social_media_engagement1.csv',  # Parent directory
        '/mnt/user-data/uploads/social_media_engagement1.csv'  # Original path (for cloud)
    ]
    
    df = None
    for path in possible_paths:
        try:
            df = pd.read_csv(path)
            print(f"✓ Successfully loaded data from: {path}")
            break
        except FileNotFoundError:
            continue
    
    if df is None:
        st.error("❌ Could not find 'social_media_engagement1.csv'. Please ensure the file is in the same directory as this script.")
        st.stop()
    
    # Convert post_time to datetime (handle mixed formats)
    df['post_time'] = pd.to_datetime(df['post_time'], format='mixed', dayfirst=False)
    df['post_date'] = df['post_time'].dt.date
    df['post_hour'] = df['post_time'].dt.hour
    df['post_month'] = df['post_time'].dt.month
    df['post_month_name'] = df['post_time'].dt.strftime('%B')
    df['week_number'] = df['post_time'].dt.isocalendar().week
    
    # Calculate engagement metrics
    df['total_engagement'] = df['likes'] + df['comments'] + df['shares']
    df['engagement_rate'] = (df['total_engagement'] / 
                            (df['total_engagement'].sum() / len(df))) * 100
    df['interaction_ratio'] = (df['comments'] + df['shares']) / (df['likes'] + 1)
    df['virality_score'] = df['shares'] / (df['likes'] + 1) * 100
    
    return df

# Load the data
df = load_data()

# Sidebar filters
st.sidebar.header("🔍 Filters")
st.sidebar.markdown("---")

# Platform filter
platforms = ['All'] + sorted(df['platform'].unique().tolist())
selected_platform = st.sidebar.selectbox("📱 Select Platform", platforms)

# Post type filter
post_types = ['All'] + sorted(df['post_type'].unique().tolist())
selected_post_type = st.sidebar.selectbox("📝 Select Post Type", post_types)

# Sentiment filter
sentiments = ['All'] + sorted(df['sentiment_score'].unique().tolist())
selected_sentiment = st.sidebar.selectbox(" Select Sentiment", sentiments)

# Day filter
days = ['All'] + sorted(df['post_day'].unique().tolist())
selected_day = st.sidebar.selectbox("📅 Select Day", days)

# Date range filter
st.sidebar.markdown("---")
st.sidebar.subheader("📆 Date Range")
min_date = df['post_date'].min()
max_date = df['post_date'].max()
date_range = st.sidebar.date_input(
    "Select date range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

# Apply filters
filtered_df = df.copy()

if selected_platform != 'All':
    filtered_df = filtered_df[filtered_df['platform'] == selected_platform]

if selected_post_type != 'All':
    filtered_df = filtered_df[filtered_df['post_type'] == selected_post_type]

if selected_sentiment != 'All':
    filtered_df = filtered_df[filtered_df['sentiment_score'] == selected_sentiment]

if selected_day != 'All':
    filtered_df = filtered_df[filtered_df['post_day'] == selected_day]

if len(date_range) == 2:
    filtered_df = filtered_df[
        (filtered_df['post_date'] >= date_range[0]) & 
        (filtered_df['post_date'] <= date_range[1])
    ]

# Main dashboard
st.title("📊 Social Media Engagement Analytics Dashboard")
st.markdown("### Real-time insights into your social media performance")
st.markdown("---")

# Display filter summary
if selected_platform != 'All' or selected_post_type != 'All' or selected_sentiment != 'All':
    filter_text = "**Active Filters:** "
    filters = []
    if selected_platform != 'All':
        filters.append(f"Platform: {selected_platform}")
    if selected_post_type != 'All':
        filters.append(f"Type: {selected_post_type}")
    if selected_sentiment != 'All':
        filters.append(f"Sentiment: {selected_sentiment}")
    st.info(filter_text + " | ".join(filters))

# Key Metrics Row
st.markdown("### 📈 Key Performance Indicators")
col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    total_posts = len(filtered_df)
    st.metric(
        label="Total Posts",
        value=f"{total_posts:,}",
        delta=f"{(total_posts/len(df)*100):.1f}% of total"
    )

with col2:
    total_likes = filtered_df['likes'].sum()
    avg_likes = filtered_df['likes'].mean()
    st.metric(
        label="Total Likes",
        value=f"{total_likes:,}",
        delta=f"Avg: {avg_likes:.0f}"
    )

with col3:
    total_comments = filtered_df['comments'].sum()
    avg_comments = filtered_df['comments'].mean()
    st.metric(
        label="Total Comments",
        value=f"{total_comments:,}",
        delta=f"Avg: {avg_comments:.0f}"
    )

with col4:
    total_shares = filtered_df['shares'].sum()
    avg_shares = filtered_df['shares'].mean()
    st.metric(
        label="Total Shares",
        value=f"{total_shares:,}",
        delta=f"Avg: {avg_shares:.0f}"
    )

with col5:
    total_engagement = filtered_df['total_engagement'].sum()
    avg_engagement = filtered_df['total_engagement'].mean()
    st.metric(
        label="Total Engagement",
        value=f"{total_engagement:,}",
        delta=f"Avg: {avg_engagement:.0f}"
    )

st.markdown("---")

# Row 1: Engagement trends and platform comparison
col1, col2 = st.columns([2, 1])

with col1:
    st.markdown("### 📊 Engagement Trends Over Time")
    
    # Group by date
    daily_engagement = filtered_df.groupby('post_date').agg({
        'likes': 'sum',
        'comments': 'sum',
        'shares': 'sum',
        'total_engagement': 'sum'
    }).reset_index()
    
    fig = go.Figure()
    
    fig.add_trace(go.Scatter(
        x=daily_engagement['post_date'],
        y=daily_engagement['likes'],
        name='Likes',
        mode='lines+markers',
        line=dict(color='#3b5998', width=2),
        marker=dict(size=6)
    ))
    
    fig.add_trace(go.Scatter(
        x=daily_engagement['post_date'],
        y=daily_engagement['comments'],
        name='Comments',
        mode='lines+markers',
        line=dict(color='#00acee', width=2),
        marker=dict(size=6)
    ))
    
    fig.add_trace(go.Scatter(
        x=daily_engagement['post_date'],
        y=daily_engagement['shares'],
        name='Shares',
        mode='lines+markers',
        line=dict(color='#E1306C', width=2),
        marker=dict(size=6)
    ))
    
    fig.update_layout(
        height=400,
        hovermode='x unified',
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        xaxis=dict(showgrid=True, gridcolor='lightgray'),
        yaxis=dict(showgrid=True, gridcolor='lightgray'),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
    )
    
    st.plotly_chart(fig, use_container_width=True)

with col2:
    st.markdown("### 📱 Platform Distribution")
    
    platform_stats = filtered_df.groupby('platform').agg({
        'total_engagement': 'sum',
        'post_id': 'count'
    }).reset_index()
    platform_stats.columns = ['platform', 'engagement', 'posts']
    
    fig = px.pie(
        platform_stats,
        values='engagement',
        names='platform',
        color='platform',
        color_discrete_map={
            'Facebook': '#3b5998',
            'Instagram': '#E1306C',
            'Twitter': '#00acee'
        },
        hole=0.4
    )
    
    fig.update_traces(
        textposition='inside',
        textinfo='percent+label',
        hovertemplate='<b>%{label}</b><br>Engagement: %{value:,}<br>Percentage: %{percent}'
    )
    
    fig.update_layout(
        height=400,
        showlegend=True,
        legend=dict(orientation="h", yanchor="bottom", y=-0.2, xanchor="center", x=0.5)
    )
    
    st.plotly_chart(fig, use_container_width=True)

st.markdown("---")

# Row 2: Post type performance and sentiment analysis
col1, col2 = st.columns(2)

with col1:
    st.markdown("### 📝 Performance by Post Type")
    
    post_type_stats = filtered_df.groupby('post_type').agg({
        'likes': 'mean',
        'comments': 'mean',
        'shares': 'mean',
        'total_engagement': 'mean'
    }).reset_index().round(0)
    
    fig = go.Figure()
    
    fig.add_trace(go.Bar(
        x=post_type_stats['post_type'],
        y=post_type_stats['likes'],
        name='Avg Likes',
        marker_color='#3b5998',
        text=post_type_stats['likes'],
        textposition='auto',
    ))
    
    fig.add_trace(go.Bar(
        x=post_type_stats['post_type'],
        y=post_type_stats['comments'],
        name='Avg Comments',
        marker_color='#00acee',
        text=post_type_stats['comments'],
        textposition='auto',
    ))
    
    fig.add_trace(go.Bar(
        x=post_type_stats['post_type'],
        y=post_type_stats['shares'],
        name='Avg Shares',
        marker_color='#E1306C',
        text=post_type_stats['shares'],
        textposition='auto',
    ))
    
    fig.update_layout(
        barmode='group',
        height=400,
        hovermode='x unified',
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        xaxis=dict(showgrid=False),
        yaxis=dict(showgrid=True, gridcolor='lightgray'),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
    )
    
    st.plotly_chart(fig, use_container_width=True)

with col2:
    st.markdown("### 😊 Sentiment Analysis")
    
    sentiment_stats = filtered_df.groupby('sentiment_score').agg({
        'total_engagement': 'sum',
        'post_id': 'count'
    }).reset_index()
    
    colors = {
        'positive': '#2ecc71',
        'neutral': '#f39c12',
        'negative': '#e74c3c'
    }
    
    fig = go.Figure()
    
    fig.add_trace(go.Bar(
        x=sentiment_stats['sentiment_score'],
        y=sentiment_stats['total_engagement'],
        marker_color=[colors.get(s, '#95a5a6') for s in sentiment_stats['sentiment_score']],
        text=sentiment_stats['total_engagement'],
        textposition='auto',
        hovertemplate='<b>%{x}</b><br>Total Engagement: %{y:,}<br><extra></extra>'
    ))
    
    fig.update_layout(
        height=400,
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        xaxis=dict(title='Sentiment', showgrid=False),
        yaxis=dict(title='Total Engagement', showgrid=True, gridcolor='lightgray'),
    )
    
    st.plotly_chart(fig, use_container_width=True)

st.markdown("---")

# Row 3: Time-based analysis
col1, col2 = st.columns(2)

with col1:
    st.markdown("### 🕐 Best Posting Hours")
    
    hourly_stats = filtered_df.groupby('post_hour').agg({
        'total_engagement': 'mean',
        'post_id': 'count'
    }).reset_index()
    hourly_stats.columns = ['hour', 'avg_engagement', 'post_count']
    
    fig = go.Figure()
    
    fig.add_trace(go.Bar(
        x=hourly_stats['hour'],
        y=hourly_stats['avg_engagement'],
        marker=dict(
            color=hourly_stats['avg_engagement'],
            colorscale='Viridis',
            showscale=True,
            colorbar=dict(title="Avg<br>Engagement")
        ),
        text=hourly_stats['avg_engagement'].round(0),
        textposition='auto',
        hovertemplate='<b>Hour: %{x}:00</b><br>Avg Engagement: %{y:.0f}<br><extra></extra>'
    ))
    
    fig.update_layout(
        height=400,
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        xaxis=dict(
            title='Hour of Day',
            tickmode='linear',
            tick0=0,
            dtick=2,
            showgrid=False
        ),
        yaxis=dict(title='Average Engagement', showgrid=True, gridcolor='lightgray'),
    )
    
    st.plotly_chart(fig, use_container_width=True)

with col2:
    st.markdown("### 📅 Performance by Day of Week")
    
    # Define day order
    day_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
    
    day_stats = filtered_df.groupby('post_day').agg({
        'total_engagement': 'mean',
        'post_id': 'count'
    }).reset_index()
    day_stats.columns = ['day', 'avg_engagement', 'post_count']
    
    # Reorder days
    day_stats['day'] = pd.Categorical(day_stats['day'], categories=day_order, ordered=True)
    day_stats = day_stats.sort_values('day')
    
    fig = px.bar(
        day_stats,
        x='day',
        y='avg_engagement',
        color='avg_engagement',
        color_continuous_scale='Blues',
        text='avg_engagement'
    )
    
    fig.update_traces(
        texttemplate='%{text:.0f}',
        textposition='outside',
        hovertemplate='<b>%{x}</b><br>Avg Engagement: %{y:.0f}<br><extra></extra>'
    )
    
    fig.update_layout(
        height=400,
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        xaxis=dict(title='Day of Week', showgrid=False),
        yaxis=dict(title='Average Engagement', showgrid=True, gridcolor='lightgray'),
        showlegend=False
    )
    
    st.plotly_chart(fig, use_container_width=True)

st.markdown("---")

# Row 4: Advanced metrics
col1, col2 = st.columns(2)

with col1:
    st.markdown("### 🎯 Engagement Heatmap (Hour vs Day)")
    
    heatmap_data = filtered_df.groupby(['post_day', 'post_hour'])['total_engagement'].mean().reset_index()
    heatmap_pivot = heatmap_data.pivot(index='post_hour', columns='post_day', values='total_engagement')
    
    # Reorder columns
    heatmap_pivot = heatmap_pivot[day_order] if all(d in heatmap_pivot.columns for d in day_order) else heatmap_pivot
    
    fig = go.Figure(data=go.Heatmap(
        z=heatmap_pivot.values,
        x=heatmap_pivot.columns,
        y=heatmap_pivot.index,
        colorscale='RdYlGn',
        hoverongaps=False,
        hovertemplate='<b>Day: %{x}</b><br>Hour: %{y}:00<br>Avg Engagement: %{z:.0f}<br><extra></extra>'
    ))
    
    fig.update_layout(
        height=400,
        xaxis=dict(title='Day of Week', side='bottom'),
        yaxis=dict(title='Hour of Day', autorange='reversed'),
    )
    
    st.plotly_chart(fig, use_container_width=True)

with col2:
    st.markdown("### 🔥 Top Performing Posts")
    
    top_posts = filtered_df.nlargest(10, 'total_engagement')[
        ['post_id', 'platform', 'post_type', 'total_engagement', 'sentiment_score', 'post_day']
    ].reset_index(drop=True)
    
    top_posts.index = top_posts.index + 1
    top_posts.columns = ['Post ID', 'Platform', 'Type', 'Engagement', 'Sentiment', 'Day']
    
    st.dataframe(
        top_posts,
        use_container_width=True,
        height=400
    )

st.markdown("---")

# Row 5: Cross-platform comparison
st.markdown("### 🔄 Cross-Platform Comparison")

tab1, tab2, tab3 = st.tabs(["📊 By Metrics", "📝 By Post Type", "😊 By Sentiment"])

with tab1:
    platform_metrics = filtered_df.groupby('platform').agg({
        'likes': 'mean',
        'comments': 'mean',
        'shares': 'mean',
        'total_engagement': 'mean',
        'engagement_rate': 'mean'
    }).reset_index().round(2)
    
    fig = go.Figure()
    
    metrics = ['likes', 'comments', 'shares']
    colors_metrics = ['#3b5998', '#00acee', '#E1306C']
    
    for i, metric in enumerate(metrics):
        fig.add_trace(go.Bar(
            name=metric.capitalize(),
            x=platform_metrics['platform'],
            y=platform_metrics[metric],
            marker_color=colors_metrics[i],
            text=platform_metrics[metric].round(0),
            textposition='auto',
        ))
    
    fig.update_layout(
        barmode='group',
        height=400,
        hovermode='x unified',
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        xaxis=dict(title='Platform', showgrid=False),
        yaxis=dict(title='Average Count', showgrid=True, gridcolor='lightgray'),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
    )
    
    st.plotly_chart(fig, use_container_width=True)

with tab2:
    platform_posttype = filtered_df.groupby(['platform', 'post_type']).agg({
        'total_engagement': 'mean'
    }).reset_index()
    
    fig = px.bar(
        platform_posttype,
        x='platform',
        y='total_engagement',
        color='post_type',
        barmode='group',
        text='total_engagement',
        color_discrete_sequence=px.colors.qualitative.Set2
    )
    
    fig.update_traces(
        texttemplate='%{text:.0f}',
        textposition='outside'
    )
    
    fig.update_layout(
        height=400,
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        xaxis=dict(title='Platform', showgrid=False),
        yaxis=dict(title='Average Engagement', showgrid=True, gridcolor='lightgray'),
        legend=dict(title='Post Type', orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
    )
    
    st.plotly_chart(fig, use_container_width=True)

with tab3:
    platform_sentiment = filtered_df.groupby(['platform', 'sentiment_score']).agg({
        'total_engagement': 'mean'
    }).reset_index()
    
    sentiment_colors_map = {
        'positive': '#2ecc71',
        'neutral': '#f39c12',
        'negative': '#e74c3c'
    }
    
    fig = px.bar(
        platform_sentiment,
        x='platform',
        y='total_engagement',
        color='sentiment_score',
        barmode='group',
        text='total_engagement',
        color_discrete_map=sentiment_colors_map
    )
    
    fig.update_traces(
        texttemplate='%{text:.0f}',
        textposition='outside'
    )
    
    fig.update_layout(
        height=400,
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        xaxis=dict(title='Platform', showgrid=False),
        yaxis=dict(title='Average Engagement', showgrid=True, gridcolor='lightgray'),
        legend=dict(title='Sentiment', orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
    )
    
    st.plotly_chart(fig, use_container_width=True)

st.markdown("---")

# Statistical Summary
st.markdown("### 📊 Statistical Summary")

col1, col2 = st.columns(2)

with col1:
    st.markdown("#### Engagement Metrics Summary")
    summary_stats = filtered_df[['likes', 'comments', 'shares', 'total_engagement']].describe().round(2)
    st.dataframe(summary_stats, use_container_width=True)

with col2:
    st.markdown("#### Correlation Matrix")
    corr_data = filtered_df[['likes', 'comments', 'shares', 'engagement_rate']].corr()
    
    fig = go.Figure(data=go.Heatmap(
        z=corr_data.values,
        x=corr_data.columns,
        y=corr_data.columns,
        colorscale='RdBu',
        zmid=0,
        text=corr_data.values.round(2),
        texttemplate='%{text}',
        textfont={"size": 12},
        hoverongaps=False
    ))
    
    fig.update_layout(
        height=300,
        margin=dict(l=20, r=20, t=20, b=20)
    )
    
    st.plotly_chart(fig, use_container_width=True)

st.markdown("---")

# Data Export Section
st.markdown("### 💾 Export Data")

col1, col2, col3 = st.columns(3)

with col1:
    # Prepare filtered data for download
    csv = filtered_df.to_csv(index=False).encode('utf-8')
    st.download_button(
        label="📥 Download Filtered Data (CSV)",
        data=csv,
        file_name=f'social_media_filtered_data_{datetime.now().strftime("%Y%m%d")}.csv',
        mime='text/csv',
    )

with col2:
    # Prepare summary statistics
    summary_export = filtered_df.groupby('platform').agg({
        'likes': ['mean', 'sum'],
        'comments': ['mean', 'sum'],
        'shares': ['mean', 'sum'],
        'total_engagement': ['mean', 'sum']
    }).round(2)
    
    summary_csv = summary_export.to_csv().encode('utf-8')
    st.download_button(
        label="📥 Download Summary Stats (CSV)",
        data=summary_csv,
        file_name=f'social_media_summary_{datetime.now().strftime("%Y%m%d")}.csv',
        mime='text/csv',
    )

with col3:
    st.info(f"**Showing {len(filtered_df)} out of {len(df)} posts**")

# Footer
st.markdown("---")
st.markdown("""
    <div style='text-align: center; color: gray; padding: 20px;'>
        <p>Social Media Engagement Analytics Dashboard | Built with Streamlit & Plotly</p>
        <p>Data Analysis Project | 2024</p>
    </div>
""", unsafe_allow_html=True)
