import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.naive_bayes import MultinomialNB
from sklearn.svm import SVC
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score
from sklearn.pipeline import Pipeline
import matplotlib.pyplot as plt
import seaborn as sns
import re
from collections import Counter
import joblib

class EmailClassifier:
    def __init__(self, csv_file):
        """Initialize the email classifier"""
        self.df = pd.read_csv(csv_file)
        self.df['sent_date'] = pd.to_datetime(self.df['sent_date'])
        self.vectorizer = TfidfVectorizer(max_features=1000, stop_words='english')
        self.models = {}
        self.best_model = None
        
    def preprocess_text(self, text):
        """Clean and preprocess text data"""
        # Convert to lowercase
        text = str(text).lower()
        # Remove special characters and digits
        text = re.sub(r'[^a-zA-Z\s]', '', text)
        # Remove extra whitespace
        text = ' '.join(text.split())
        return text
    
    def create_features(self):
        """Create additional features for classification"""
        # Preprocess text
        self.df['body_clean'] = self.df['body'].apply(self.preprocess_text)
        self.df['subject_clean'] = self.df['subject'].apply(self.preprocess_text)
        
        # Combine subject and body for better classification
        self.df['combined_text'] = self.df['subject_clean'] + ' ' + self.df['body_clean']
        
        # Create categorical features
        def categorize_urgency(text):
            urgent_words = ['urgent', 'critical', 'immediate', 'asap', 'emergency']
            return 1 if any(word in text.lower() for word in urgent_words) else 0
        
        def categorize_sentiment(text):
            positive_words = ['thank', 'great', 'excellent', 'good', 'helpful']
            negative_words = ['error', 'problem', 'issue', 'unable', 'cannot']
            
            pos_count = sum(1 for word in positive_words if word in text.lower())
            neg_count = sum(1 for word in negative_words if word in text.lower())
            
            if neg_count > pos_count:
                return -1  # Negative
            elif pos_count > neg_count:
                return 1   # Positive
            else:
                return 0   # Neutral
        
        self.df['is_urgent'] = self.df['combined_text'].apply(categorize_urgency)
        self.df['sentiment_score'] = self.df['combined_text'].apply(categorize_sentiment)
        
        # Extract email domain
        self.df['domain'] = self.df['sender'].str.extract(r'@(.+)')[0]
        
    def create_labels(self):
        """Create labels for classification based on email content"""
        def get_category(text):
            text_lower = text.lower()
            
            if any(word in text_lower for word in ['login', 'password', 'account', 'verify', 'access']):
                return 'Account_Issues'
            elif any(word in text_lower for word in ['billing', 'charge', 'refund', 'pricing', 'payment']):
                return 'Billing_Issues'
            elif any(word in text_lower for word in ['server', 'down', 'system', 'downtime', 'inaccessible']):
                return 'System_Issues'
            elif any(word in text_lower for word in ['integration', 'api', 'crm', 'third-party']):
                return 'Integration_Questions'
            elif any(word in text_lower for word in ['subscription', 'plan', 'tier', 'upgrade']):
                return 'Subscription_Questions'
            else:
                return 'General_Inquiry'
        
        self.df['category'] = self.df['combined_text'].apply(get_category)
        
    def prepare_data(self):
        """Prepare data for machine learning"""
        self.create_features()
        self.create_labels()
        
        # Prepare features
        X_text = self.vectorizer.fit_transform(self.df['combined_text'])
        
        # Additional numerical features
        X_numerical = self.df[['is_urgent', 'sentiment_score', 'body_length']].values
        
        # Combine text and numerical features
        from scipy.sparse import hstack
        X = hstack([X_text, X_numerical])
        
        y = self.df['category']
        
        return X, y
    
    def train_models(self):
        """Train multiple ML models and compare performance"""
        X, y = self.prepare_data()
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)
        
        # Define models
        models = {
            'Random Forest': RandomForestClassifier(n_estimators=100, random_state=42),
            'Naive Bayes': MultinomialNB(),
            'SVM': SVC(kernel='linear', random_state=42)
        }
        
        results = {}
        
        for name, model in models.items():
            print(f"\nTraining {name}...")
            model.fit(X_train, y_train)
            y_pred = model.predict(X_test)
            
            accuracy = accuracy_score(y_test, y_pred)
            results[name] = {
                'model': model,
                'accuracy': accuracy,
                'predictions': y_pred
            }
            
            print(f"{name} Accuracy: {accuracy:.3f}")
            print(f"Classification Report for {name}:")
            print(classification_report(y_test, y_pred))
        
        # Find best model
        best_model_name = max(results.keys(), key=lambda x: results[x]['accuracy'])
        self.best_model = results[best_model_name]['model']
        
        print(f"\nBest model: {best_model_name} with accuracy: {results[best_model_name]['accuracy']:.3f}")
        
        # Plot confusion matrix for best model
        self.plot_confusion_matrix(y_test, results[best_model_name]['predictions'], best_model_name)
        
        return results
    
    def plot_confusion_matrix(self, y_true, y_pred, model_name):
        """Plot confusion matrix"""
        cm = confusion_matrix(y_true, y_pred)
        
        plt.figure(figsize=(10, 8))
        sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', 
                    xticklabels=sorted(set(y_true)), 
                    yticklabels=sorted(set(y_true)))
        plt.title(f'Confusion Matrix - {model_name}')
        plt.xlabel('Predicted')
        plt.ylabel('Actual')
        plt.tight_layout()
        plt.show()
    
    def predict_new_email(self, subject, body):
        """Predict category for a new email"""
        if self.best_model is None:
            raise ValueError("Model not trained yet. Call train_models() first.")
        
        # Preprocess new email
        subject_clean = self.preprocess_text(subject)
        body_clean = self.preprocess_text(body)
        combined_text = subject_clean + ' ' + body_clean
        
        # Create features
        is_urgent = 1 if any(word in combined_text.lower() for word in ['urgent', 'critical', 'immediate']) else 0
        
        positive_words = ['thank', 'great', 'excellent', 'good']
        negative_words = ['error', 'problem', 'issue', 'unable']
        pos_count = sum(1 for word in positive_words if word in combined_text.lower())
        neg_count = sum(1 for word in negative_words if word in combined_text.lower())
        
        if neg_count > pos_count:
            sentiment_score = -1
        elif pos_count > neg_count:
            sentiment_score = 1
        else:
            sentiment_score = 0
        
        body_length = len(body)
        
        # Vectorize text
        text_vector = self.vectorizer.transform([combined_text])
        
        # Combine features
        from scipy.sparse import hstack
        features = hstack([text_vector, [[is_urgent, sentiment_score, body_length]]])
        
        # Predict
        prediction = self.best_model.predict(features)[0]
        probabilities = self.best_model.predict_proba(features)[0]
        
        return prediction, probabilities
    
    def save_model(self, filename='email_classifier.joblib'):
        """Save the trained model"""
        if self.best_model is None:
            raise ValueError("No model to save. Train a model first.")
        
        model_data = {
            'model': self.best_model,
            'vectorizer': self.vectorizer
        }
        
        joblib.dump(model_data, filename)
        print(f"Model saved to {filename}")
    
    def load_model(self, filename='email_classifier.joblib'):
        """Load a saved model"""
        model_data = joblib.load(filename)
        self.best_model = model_data['model']
        self.vectorizer = model_data['vectorizer']
        print(f"Model loaded from {filename}")

# Usage example
if __name__ == "__main__":
    # Initialize classifier
    classifier = EmailClassifier('68b1acd44f393_Sample_Support_Emails_Dataset.csv')
    
    # Train models
    results = classifier.train_models()
    
    # Test with new email
    print("\n" + "="*50)
    print("TESTING WITH NEW EMAIL")
    print("="*50)
    
    test_subject = "Urgent: Cannot access my account"
    test_body = "I am unable to log into my account and need immediate assistance. This is critical for my work."
    
    prediction, probabilities = classifier.predict_new_email(test_subject, test_body)
    print(f"Predicted category: {prediction}")
    
    # Save model
    classifier.save_model()
