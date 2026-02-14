
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
import warnings
import os
warnings.filterwarnings('ignore')

class SocialMediaAnalyzer:
    """
    A comprehensive analyzer for social media engagement data
    """
    
    def __init__(self, filepath='social_media_engagement1.csv'):
        """Initialize the analyzer with data"""
        try:
            self.df = pd.read_csv(filepath)
            self.preprocess_data()
        except FileNotFoundError:
            print(f"❌ Error: Could not find '{filepath}'")
            print(f"Please ensure the CSV file is in the same directory as this script.")
            print(f"Current working directory: {os.getcwd()}")
            raise
        
    def preprocess_data(self):
        """Preprocess the dataset"""
        print("=" * 60)
        print("DATA PREPROCESSING")
        print("=" * 60)
        
        # Convert datetime
        self.df['post_time'] = pd.to_datetime(self.df['post_time'])
        self.df['post_date'] = self.df['post_time'].dt.date
        self.df['post_hour'] = self.df['post_time'].dt.hour
        self.df['post_month'] = self.df['post_time'].dt.month
        self.df['post_month_name'] = self.df['post_time'].dt.strftime('%B')
        self.df['day_of_week'] = self.df['post_time'].dt.dayofweek
        
        # Calculate derived metrics
        self.df['total_engagement'] = self.df['likes'] + self.df['comments'] + self.df['shares']
        self.df['engagement_rate'] = (self.df['total_engagement'] / 
                                     self.df['total_engagement'].max()) * 100
        self.df['interaction_ratio'] = (self.df['comments'] + self.df['shares']) / (self.df['likes'] + 1)
        self.df['virality_score'] = (self.df['shares'] / (self.df['likes'] + 1)) * 100
        self.df['comment_rate'] = (self.df['comments'] / (self.df['total_engagement'] + 1)) * 100
        self.df['share_rate'] = (self.df['shares'] / (self.df['total_engagement'] + 1)) * 100
        
        print("✓ Data preprocessing completed")
        print(f"  - Total records: {len(self.df)}")
        print(f"  - Date range: {self.df['post_date'].min()} to {self.df['post_date'].max()}")
        print(f"  - Platforms: {', '.join(self.df['platform'].unique())}")
        print()
        
    def basic_statistics(self):
        """Calculate and display basic statistics"""
        print("=" * 60)
        print("BASIC STATISTICS")
        print("=" * 60)
        
        print("\n1. Overall Engagement Metrics:")
        print("-" * 60)
        metrics = ['likes', 'comments', 'shares', 'total_engagement']
        stats_df = self.df[metrics].describe().round(2)
        print(stats_df)
        
        print("\n2. Platform Distribution:")
        print("-" * 60)
        platform_counts = self.df['platform'].value_counts()
        for platform, count in platform_counts.items():
            percentage = (count / len(self.df)) * 100
            print(f"  {platform}: {count} posts ({percentage:.1f}%)")
        
        print("\n3. Post Type Distribution:")
        print("-" * 60)
        posttype_counts = self.df['post_type'].value_counts()
        for ptype, count in posttype_counts.items():
            percentage = (count / len(self.df)) * 100
            print(f"  {ptype}: {count} posts ({percentage:.1f}%)")
        
        print("\n4. Sentiment Distribution:")
        print("-" * 60)
        sentiment_counts = self.df['sentiment_score'].value_counts()
        for sentiment, count in sentiment_counts.items():
            percentage = (count / len(self.df)) * 100
            print(f"  {sentiment}: {count} posts ({percentage:.1f}%)")
        print()
        
    def platform_analysis(self):
        """Analyze performance by platform"""
        print("=" * 60)
        print("PLATFORM ANALYSIS")
        print("=" * 60)
        
        platform_stats = self.df.groupby('platform').agg({
            'likes': ['mean', 'median', 'std', 'sum'],
            'comments': ['mean', 'median', 'std', 'sum'],
            'shares': ['mean', 'median', 'std', 'sum'],
            'total_engagement': ['mean', 'median', 'std', 'sum'],
            'post_id': 'count'
        }).round(2)
        
        print("\nPlatform Performance Metrics:")
        print("-" * 60)
        print(platform_stats)
        
        # Best performing platform
        best_platform = self.df.groupby('platform')['total_engagement'].mean().idxmax()
        best_engagement = self.df.groupby('platform')['total_engagement'].mean().max()
        print(f"\n🏆 Best Performing Platform: {best_platform}")
        print(f"   Average Engagement: {best_engagement:.2f}")
        print()
        
    def content_type_analysis(self):
        """Analyze performance by content type"""
        print("=" * 60)
        print("CONTENT TYPE ANALYSIS")
        print("=" * 60)
        
        content_stats = self.df.groupby('post_type').agg({
            'likes': ['mean', 'median'],
            'comments': ['mean', 'median'],
            'shares': ['mean', 'median'],
            'total_engagement': ['mean', 'median'],
            'post_id': 'count'
        }).round(2)
        
        print("\nContent Type Performance:")
        print("-" * 60)
        print(content_stats)
        
        # Best performing content type
        best_content = self.df.groupby('post_type')['total_engagement'].mean().idxmax()
        best_content_engagement = self.df.groupby('post_type')['total_engagement'].mean().max()
        print(f"\n🏆 Best Performing Content Type: {best_content}")
        print(f"   Average Engagement: {best_content_engagement:.2f}")
        print()
        
    def temporal_analysis(self):
        """Analyze temporal patterns"""
        print("=" * 60)
        print("TEMPORAL ANALYSIS")
        print("=" * 60)
        
        # Best day of week
        day_stats = self.df.groupby('post_day')['total_engagement'].mean().sort_values(ascending=False)
        print("\n1. Performance by Day of Week:")
        print("-" * 60)
        for day, engagement in day_stats.items():
            print(f"  {day}: {engagement:.2f} avg engagement")
        
        print(f"\n🏆 Best Day: {day_stats.idxmax()} ({day_stats.max():.2f} avg engagement)")
        
        # Best hour
        hour_stats = self.df.groupby('post_hour')['total_engagement'].mean().sort_values(ascending=False)
        print("\n2. Top 5 Best Hours to Post:")
        print("-" * 60)
        for i, (hour, engagement) in enumerate(hour_stats.head().items(), 1):
            print(f"  {i}. {hour:02d}:00 - {engagement:.2f} avg engagement")
        
        # Monthly trends
        monthly_stats = self.df.groupby('post_month_name')['total_engagement'].mean().sort_values(ascending=False)
        print("\n3. Performance by Month:")
        print("-" * 60)
        for month, engagement in monthly_stats.items():
            print(f"  {month}: {engagement:.2f} avg engagement")
        print()
        
    def sentiment_analysis(self):
        """Analyze sentiment impact"""
        print("=" * 60)
        print("SENTIMENT ANALYSIS")
        print("=" * 60)
        
        sentiment_stats = self.df.groupby('sentiment_score').agg({
            'likes': 'mean',
            'comments': 'mean',
            'shares': 'mean',
            'total_engagement': 'mean',
            'post_id': 'count'
        }).round(2)
        
        print("\nSentiment Impact on Engagement:")
        print("-" * 60)
        print(sentiment_stats)
        
        # Sentiment by platform
        print("\n\nSentiment Distribution by Platform:")
        print("-" * 60)
        sentiment_platform = pd.crosstab(
            self.df['platform'], 
            self.df['sentiment_score'], 
            normalize='index'
        ) * 100
        print(sentiment_platform.round(2))
        print()
        
    def correlation_analysis(self):
        """Analyze correlations between metrics"""
        print("=" * 60)
        print("CORRELATION ANALYSIS")
        print("=" * 60)
        
        # Select numeric columns
        numeric_cols = ['likes', 'comments', 'shares', 'total_engagement', 
                       'engagement_rate', 'virality_score', 'post_hour', 'day_of_week']
        
        corr_matrix = self.df[numeric_cols].corr()
        
        print("\nCorrelation Matrix:")
        print("-" * 60)
        print(corr_matrix.round(3))
        
        # Find strongest correlations
        print("\n\nStrongest Positive Correlations:")
        print("-" * 60)
        
        # Get upper triangle of correlation matrix
        mask = np.triu(np.ones_like(corr_matrix, dtype=bool), k=1)
        corr_pairs = corr_matrix.where(mask).stack().sort_values(ascending=False)
        
        for i, (pair, corr) in enumerate(corr_pairs.head(5).items(), 1):
            print(f"  {i}. {pair[0]} ↔ {pair[1]}: {corr:.3f}")
        print()
        
    def engagement_clusters(self):
        """Perform clustering analysis on posts"""
        print("=" * 60)
        print("CLUSTERING ANALYSIS")
        print("=" * 60)
        
        # Prepare features for clustering
        features = self.df[['likes', 'comments', 'shares']].values
        
        # Standardize features
        scaler = StandardScaler()
        features_scaled = scaler.fit_transform(features)
        
        # Perform K-means clustering
        kmeans = KMeans(n_clusters=3, random_state=42, n_init=10)
        self.df['cluster'] = kmeans.fit_predict(features_scaled)
        
        # Analyze clusters
        cluster_stats = self.df.groupby('cluster').agg({
            'likes': 'mean',
            'comments': 'mean',
            'shares': 'mean',
            'total_engagement': 'mean',
            'post_id': 'count'
        }).round(2)
        
        cluster_stats.index = ['Low Engagement', 'Medium Engagement', 'High Engagement']
        
        print("\nPost Clusters:")
        print("-" * 60)
        print(cluster_stats)
        
        # Cluster characteristics
        print("\n\nCluster Characteristics:")
        print("-" * 60)
        for cluster in range(3):
            cluster_name = ['Low Engagement', 'Medium Engagement', 'High Engagement'][cluster]
            cluster_data = self.df[self.df['cluster'] == cluster]
            
            print(f"\n{cluster_name}:")
            print(f"  - Posts: {len(cluster_data)}")
            print(f"  - Avg Total Engagement: {cluster_data['total_engagement'].mean():.2f}")
            print(f"  - Most common platform: {cluster_data['platform'].mode()[0]}")
            print(f"  - Most common post type: {cluster_data['post_type'].mode()[0]}")
            print(f"  - Most common sentiment: {cluster_data['sentiment_score'].mode()[0]}")
        print()
        
    def top_performers(self):
        """Identify top performing posts"""
        print("=" * 60)
        print("TOP PERFORMING POSTS")
        print("=" * 60)
        
        # Top 10 posts by engagement
        top_posts = self.df.nlargest(10, 'total_engagement')[
            ['post_id', 'platform', 'post_type', 'post_day', 'sentiment_score', 
             'likes', 'comments', 'shares', 'total_engagement']
        ]
        
        print("\nTop 10 Posts by Total Engagement:")
        print("-" * 60)
        print(top_posts.to_string(index=False))
        
        # Bottom 10 posts
        print("\n\nBottom 10 Posts by Total Engagement:")
        print("-" * 60)
        bottom_posts = self.df.nsmallest(10, 'total_engagement')[
            ['post_id', 'platform', 'post_type', 'post_day', 'sentiment_score', 
             'likes', 'comments', 'shares', 'total_engagement']
        ]
        print(bottom_posts.to_string(index=False))
        print()
        
    def key_insights(self):
        """Generate key insights and recommendations"""
        print("=" * 60)
        print("KEY INSIGHTS & RECOMMENDATIONS")
        print("=" * 60)
        
        insights = []
        
        # Platform insights
        best_platform = self.df.groupby('platform')['total_engagement'].mean().idxmax()
        insights.append(f"1. {best_platform} generates the highest average engagement")
        
        # Content type insights
        best_content = self.df.groupby('post_type')['total_engagement'].mean().idxmax()
        worst_content = self.df.groupby('post_type')['total_engagement'].mean().idxmin()
        insights.append(f"2. {best_content} posts perform best, while {worst_content} posts perform worst")
        
        # Temporal insights
        best_day = self.df.groupby('post_day')['total_engagement'].mean().idxmax()
        best_hour = self.df.groupby('post_hour')['total_engagement'].mean().idxmax()
        insights.append(f"3. Best posting time is {best_day} at {best_hour}:00")
        
        # Sentiment insights
        best_sentiment = self.df.groupby('sentiment_score')['total_engagement'].mean().idxmax()
        insights.append(f"4. Posts with {best_sentiment} sentiment perform best")
        
        # Virality insights
        avg_virality = self.df['virality_score'].mean()
        insights.append(f"5. Average virality score is {avg_virality:.2f}%")
        
        # Engagement composition
        total_eng = self.df['total_engagement'].sum()
        likes_pct = (self.df['likes'].sum() / total_eng) * 100
        comments_pct = (self.df['comments'].sum() / total_eng) * 100
        shares_pct = (self.df['shares'].sum() / total_eng) * 100
        insights.append(f"6. Engagement composition: {likes_pct:.1f}% likes, {comments_pct:.1f}% comments, {shares_pct:.1f}% shares")
        
        print("\n📊 Key Insights:")
        print("-" * 60)
        for insight in insights:
            print(f"  {insight}")
        
        print("\n\n💡 Recommendations:")
        print("-" * 60)
        print(f"  1. Focus on creating more {best_content} content")
        print(f"  2. Post primarily on {best_day}s")
        print(f"  3. Schedule posts around {best_hour}:00")
        print(f"  4. Prioritize {best_platform} for maximum reach")
        print(f"  5. Maintain {best_sentiment} sentiment in content")
        print(f"  6. Create shareable content to increase virality")
        print()
        
    def generate_report(self):
        """Generate complete analysis report"""
        print("\n" + "=" * 60)
        print("SOCIAL MEDIA ENGAGEMENT ANALYSIS REPORT")
        print("=" * 60 + "\n")
        
        self.basic_statistics()
        self.platform_analysis()
        self.content_type_analysis()
        self.temporal_analysis()
        self.sentiment_analysis()
        self.correlation_analysis()
        self.engagement_clusters()
        self.top_performers()
        self.key_insights()
        
        print("=" * 60)
        print("ANALYSIS COMPLETE")
        print("=" * 60)
        
    def export_processed_data(self, output_path):
        """Export processed data with all calculated metrics"""
        self.df.to_csv(output_path, index=False)
        print(f"\n✓ Processed data exported to: {output_path}")

# Main execution
if __name__ == "__main__":
    # Initialize analyzer with relative path
    analyzer = SocialMediaAnalyzer('social_media_engagement1.csv')
    
    # Generate complete report
    analyzer.generate_report()
    
    # Export processed data
    analyzer.export_processed_data('processed_social_media_data.csv')
