from flask import Flask, render_template, request, jsonify
import pandas as pd
import plotly.graph_objs as go
import plotly.utils
import json
from datetime import datetime
import re
from collections import Counter

app = Flask(__name__)

class EmailDashboard:
    def __init__(self, csv_file):
        self.df = pd.read_csv(csv_file)
        self.df['sent_date'] = pd.to_datetime(self.df['sent_date'])
        self.df['day_of_week'] = self.df['sent_date'].dt.day_name()
        self.df['hour'] = self.df['sent_date'].dt.hour
        self.df['body_length'] = self.df['body'].str.len()
        
    def get_basic_stats(self):
        """Get basic statistics"""
        return {
            'total_emails': len(self.df),
            'unique_senders': self.df['sender'].nunique(),
            'date_range': {
                'start': self.df['sent_date'].min().strftime('%Y-%m-%d'),
                'end': self.df['sent_date'].max().strftime('%Y-%m-%d')
            },
            'avg_body_length': int(self.df['body_length'].mean())
        }
    
    def get_sender_stats(self):
        """Get sender statistics"""
        sender_counts = self.df['sender'].value_counts().head(10)
        return {
            'labels': sender_counts.index.tolist(),
            'values': sender_counts.values.tolist()
        }
    
    def get_timing_stats(self):
        """Get timing statistics"""
        # Day of week
        day_counts = self.df['day_of_week'].value_counts()
        day_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
        day_data = [day_counts.get(day, 0) for day in day_order]
        
        # Hour distribution
        hour_counts = self.df['hour'].value_counts().sort_index()
        
        return {
            'days': {
                'labels': day_order,
                'values': day_data
            },
            'hours': {
                'labels': hour_counts.index.tolist(),
                'values': hour_counts.values.tolist()
            }
        }
    
    def get_issue_categories(self):
        """Categorize issues"""
        def categorize_email(text):
            text_lower = text.lower()
            if any(word in text_lower for word in ['login', 'password', 'account', 'verify']):
                return 'Account Issues'
            elif any(word in text_lower for word in ['billing', 'charge', 'refund', 'pricing']):
                return 'Billing Issues'
            elif any(word in text_lower for word in ['server', 'down', 'system', 'downtime']):
                return 'System Issues'
            elif any(word in text_lower for word in ['integration', 'api', 'crm']):
                return 'Integration Questions'
            else:
                return 'General Inquiry'
        
        self.df['category'] = self.df['body'].apply(categorize_email)
        category_counts = self.df['category'].value_counts()
        
        return {
            'labels': category_counts.index.tolist(),
            'values': category_counts.values.tolist()
        }
    
    def get_sentiment_analysis(self):
        """Basic sentiment analysis"""
        def classify_sentiment(text):
            positive_keywords = ['help', 'support', 'thank', 'great', 'excellent', 'good']
            negative_keywords = ['urgent', 'critical', 'error', 'issue', 'problem', 'unable', 'cannot', 'down']
            
            text_lower = text.lower()
            pos_count = sum(1 for word in positive_keywords if word in text_lower)
            neg_count = sum(1 for word in negative_keywords if word in text_lower)
            
            if neg_count > pos_count:
                return 'Negative'
            elif pos_count > neg_count:
                return 'Positive'
            else:
                return 'Neutral'
        
        self.df['sentiment'] = self.df['body'].apply(classify_sentiment)
        sentiment_counts = self.df['sentiment'].value_counts()
        
        return {
            'labels': sentiment_counts.index.tolist(),
            'values': sentiment_counts.values.tolist()
        }
    
    def get_recent_emails(self, limit=10):
        """Get recent emails"""
        recent = self.df.nlargest(limit, 'sent_date')[['sender', 'subject', 'sent_date']]
        return recent.to_dict('records')

# Initialize dashboard
dashboard = EmailDashboard('68b1acd44f393_Sample_Support_Emails_Dataset.csv')

@app.route('/')
def index():
    """Main dashboard page"""
    return render_template('dashboard.html')

@app.route('/api/stats')
def api_stats():
    """API endpoint for basic statistics"""
    return jsonify(dashboard.get_basic_stats())

@app.route('/api/senders')
def api_senders():
    """API endpoint for sender statistics"""
    return jsonify(dashboard.get_sender_stats())

@app.route('/api/timing')
def api_timing():
    """API endpoint for timing statistics"""
    return jsonify(dashboard.get_timing_stats())

@app.route('/api/categories')
def api_categories():
    """API endpoint for issue categories"""
    return jsonify(dashboard.get_issue_categories())

@app.route('/api/sentiment')
def api_sentiment():
    """API endpoint for sentiment analysis"""
    return jsonify(dashboard.get_sentiment_analysis())

@app.route('/api/recent')
def api_recent():
    """API endpoint for recent emails"""
    return jsonify(dashboard.get_recent_emails())

if __name__ == '__main__':
    import os
    port = int(os.environ.get('PORT', 5000))
    debug = os.environ.get('FLASK_DEBUG', 'False').lower() == 'true'
    app.run(debug=debug, host='0.0.0.0', port=port)
