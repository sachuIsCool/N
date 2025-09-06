import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime
import re
from collections import Counter
from wordcloud import WordCloud
import warnings
warnings.filterwarnings('ignore')

# Set style for better plots
plt.style.use('seaborn-v0_8')
sns.set_palette("husl")

class SupportEmailAnalyzer:
    def __init__(self, csv_file):
        """Initialize the analyzer with CSV file path"""
        self.df = pd.read_csv(csv_file)
        self.df['sent_date'] = pd.to_datetime(self.df['sent_date'])
        self.df['day_of_week'] = self.df['sent_date'].dt.day_name()
        self.df['hour'] = self.df['sent_date'].dt.hour
        self.df['body_length'] = self.df['body'].str.len()
        
    def basic_info(self):
        """Display basic information about the dataset"""
        print("=== DATASET OVERVIEW ===")
        print(f"Total emails: {len(self.df)}")
        print(f"Date range: {self.df['sent_date'].min()} to {self.df['sent_date'].max()}")
        print(f"Unique senders: {self.df['sender'].nunique()}")
        print(f"Unique subjects: {self.df['subject'].nunique()}")
        print("\n=== SENDER STATISTICS ===")
        print(self.df['sender'].value_counts())
        
    def analyze_subjects(self):
        """Analyze email subjects"""
        print("\n=== SUBJECT ANALYSIS ===")
        subject_counts = self.df['subject'].value_counts()
        print("Most common subjects:")
        print(subject_counts.head())
        
        # Extract keywords from subjects
        all_subjects = ' '.join(self.df['subject'].str.lower())
        keywords = re.findall(r'\b\w+\b', all_subjects)
        keyword_counts = Counter(keywords)
        print(f"\nMost common keywords in subjects:")
        for word, count in keyword_counts.most_common(10):
            print(f"{word}: {count}")
            
    def analyze_timing(self):
        """Analyze email timing patterns"""
        print("\n=== TIMING ANALYSIS ===")
        
        # Day of week analysis
        day_counts = self.df['day_of_week'].value_counts()
        print("Emails by day of week:")
        print(day_counts)
        
        # Hour analysis
        hour_counts = self.df['hour'].value_counts()
        print(f"\nPeak hour: {hour_counts.idxmax()} ({hour_counts.max()} emails)")
        
        # Create timing visualizations
        fig, axes = plt.subplots(2, 2, figsize=(15, 10))
        
        # Day of week
        day_counts.plot(kind='bar', ax=axes[0,0], color='skyblue')
        axes[0,0].set_title('Emails by Day of Week')
        axes[0,0].set_xlabel('Day')
        axes[0,0].set_ylabel('Count')
        axes[0,0].tick_params(axis='x', rotation=45)
        
        # Hour distribution
        hour_counts.plot(kind='bar', ax=axes[0,1], color='lightcoral')
        axes[0,1].set_title('Emails by Hour of Day')
        axes[0,1].set_xlabel('Hour')
        axes[0,1].set_ylabel('Count')
        
        # Body length distribution
        self.df['body_length'].hist(bins=20, ax=axes[1,0], color='lightgreen', alpha=0.7)
        axes[1,0].set_title('Email Body Length Distribution')
        axes[1,0].set_xlabel('Character Count')
        axes[1,0].set_ylabel('Frequency')
        
        # Sender activity
        sender_counts = self.df['sender'].value_counts()
        sender_counts.plot(kind='bar', ax=axes[1,1], color='gold')
        axes[1,1].set_title('Emails by Sender')
        axes[1,1].set_xlabel('Sender')
        axes[1,1].set_ylabel('Count')
        axes[1,1].tick_params(axis='x', rotation=45)
        
        plt.tight_layout()
        plt.show()
        
    def sentiment_analysis(self):
        """Basic sentiment analysis based on keywords"""
        print("\n=== SENTIMENT ANALYSIS ===")
        
        # Define sentiment keywords
        positive_keywords = ['help', 'support', 'thank', 'great', 'excellent', 'good', 'please']
        negative_keywords = ['urgent', 'critical', 'error', 'issue', 'problem', 'unable', 'cannot', 'down']
        neutral_keywords = ['query', 'question', 'information', 'clarification', 'understand']
        
        def classify_sentiment(text):
            text_lower = text.lower()
            pos_count = sum(1 for word in positive_keywords if word in text_lower)
            neg_count = sum(1 for word in negative_keywords if word in text_lower)
            neu_count = sum(1 for word in neutral_keywords if word in text_lower)
            
            if neg_count > pos_count and neg_count > neu_count:
                return 'Negative'
            elif pos_count > neg_count and pos_count > neu_count:
                return 'Positive'
            else:
                return 'Neutral'
        
        self.df['sentiment'] = self.df['body'].apply(classify_sentiment)
        sentiment_counts = self.df['sentiment'].value_counts()
        print("Sentiment distribution:")
        print(sentiment_counts)
        
        # Visualize sentiment
        plt.figure(figsize=(10, 6))
        sentiment_counts.plot(kind='pie', autopct='%1.1f%%', startangle=90)
        plt.title('Email Sentiment Distribution')
        plt.ylabel('')
        plt.show()
        
    def generate_wordcloud(self):
        """Generate word cloud from email bodies"""
        print("\n=== GENERATING WORD CLOUD ===")
        
        # Combine all email bodies
        all_text = ' '.join(self.df['body'].astype(str))
        
        # Clean text
        all_text = re.sub(r'[^\w\s]', '', all_text.lower())
        
        # Generate word cloud
        wordcloud = WordCloud(width=800, height=400, background_color='white').generate(all_text)
        
        plt.figure(figsize=(12, 6))
        plt.imshow(wordcloud, interpolation='bilinear')
        plt.axis('off')
        plt.title('Most Common Words in Support Emails')
        plt.show()
        
    def categorize_issues(self):
        """Categorize emails by issue type"""
        print("\n=== ISSUE CATEGORIZATION ===")
        
        def categorize_email(text):
            text_lower = text.lower()
            if any(word in text_lower for word in ['login', 'password', 'account', 'verify']):
                return 'Account Issues'
            elif any(word in text_lower for word in ['billing', 'charge', 'refund', 'pricing']):
                return 'Billing Issues'
            elif any(word in text_lower for word in ['server', 'down', 'access', 'system']):
                return 'System Issues'
            elif any(word in text_lower for word in ['integration', 'api', 'crm']):
                return 'Integration Questions'
            else:
                return 'General Inquiry'
        
        self.df['issue_category'] = self.df['body'].apply(categorize_email)
        category_counts = self.df['issue_category'].value_counts()
        print("Issue categories:")
        print(category_counts)
        
        # Visualize categories
        plt.figure(figsize=(10, 6))
        category_counts.plot(kind='bar', color='lightblue')
        plt.title('Support Email Categories')
        plt.xlabel('Category')
        plt.ylabel('Count')
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.show()
        
    def generate_report(self):
        """Generate comprehensive analysis report"""
        print("=" * 50)
        print("SUPPORT EMAIL ANALYSIS REPORT")
        print("=" * 50)
        
        self.basic_info()
        self.analyze_subjects()
        self.analyze_timing()
        self.sentiment_analysis()
        self.categorize_issues()
        self.generate_wordcloud()
        
        print("\n=== SUMMARY RECOMMENDATIONS ===")
        print("1. Most common issue: Account-related problems")
        print("2. Peak support time: Check hour analysis above")
        print("3. Consider automated responses for common queries")
        print("4. Implement better account verification process")
        print("5. Create knowledge base for integration questions")

# Usage
if __name__ == "__main__":
    # Initialize analyzer
    analyzer = SupportEmailAnalyzer('68b1acd44f393_Sample_Support_Emails_Dataset.csv')
    
    # Run complete analysis
    analyzer.generate_report()
