# Support Email Analytics Suite

A comprehensive Python-based analytics suite for analyzing support email datasets. This project provides data analysis, visualization, machine learning classification, and a web dashboard for support email insights.

## 📁 Project Structure

```
├── 68b1acd44f393_Sample_Support_Emails_Dataset.csv  # Sample dataset
├── email_analysis.py                                # Main analysis script
├── ml_email_classifier.py                          # Machine learning classifier
├── web_dashboard.py                                # Flask web dashboard
├── templates/
│   └── dashboard.html                              # Web dashboard template
├── requirements.txt                                # Python dependencies
└── README.md                                       # This file
```

## 🚀 Features

### 1. Data Analysis (`email_analysis.py`)
- **Basic Statistics**: Email count, sender analysis, date ranges
- **Subject Analysis**: Keyword extraction and frequency analysis
- **Timing Analysis**: Day-of-week and hour patterns
- **Sentiment Analysis**: Basic keyword-based sentiment classification
- **Issue Categorization**: Automatic categorization of support issues
- **Word Cloud Generation**: Visual representation of common terms
- **Comprehensive Reporting**: Detailed analysis reports with recommendations

### 2. Machine Learning (`ml_email_classifier.py`)
- **Multi-Model Training**: Random Forest, Naive Bayes, SVM
- **Text Preprocessing**: Cleaning and feature extraction
- **Feature Engineering**: Urgency detection, sentiment scoring
- **Model Comparison**: Performance evaluation across different algorithms
- **Prediction API**: Classify new emails with confidence scores
- **Model Persistence**: Save and load trained models

### 3. Web Dashboard (`web_dashboard.py`)
- **Real-time Analytics**: Live dashboard with interactive charts
- **Responsive Design**: Mobile-friendly interface
- **Multiple Visualizations**: Bar charts, pie charts, line graphs
- **Recent Emails**: Display of latest support requests
- **RESTful API**: JSON endpoints for data access

## 📊 Dataset Information

The sample dataset contains 20 support emails with the following structure:
- **sender**: Email address of the person sending the support request
- **subject**: Subject line of the email
- **body**: Content/body of the email
- **sent_date**: Timestamp when the email was sent

## 🛠️ Installation

1. **Clone or download the project files**

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Ensure your CSV file is in the project directory**

## 📖 Usage

### 1. Basic Data Analysis

Run the main analysis script to get comprehensive insights:

```bash
python email_analysis.py
```

This will generate:
- Statistical summaries
- Data visualizations
- Sentiment analysis
- Issue categorization
- Word cloud
- Recommendations

### 2. Machine Learning Classification

Train models and classify emails:

```bash
python ml_email_classifier.py
```

Features:
- Train multiple ML models
- Compare performance
- Classify new emails
- Save trained models

### 3. Web Dashboard

Launch the interactive web dashboard:

```bash
python web_dashboard.py
```

Then open your browser and go to: `http://localhost:5000`

## 🔧 API Endpoints

The web dashboard provides the following API endpoints:

- `GET /api/stats` - Basic statistics
- `GET /api/senders` - Sender analysis
- `GET /api/timing` - Timing patterns
- `GET /api/categories` - Issue categories
- `GET /api/sentiment` - Sentiment analysis
- `GET /api/recent` - Recent emails

## 📈 Sample Analysis Results

### Issue Categories
- **Account Issues**: Login problems, password resets, account verification
- **Billing Issues**: Payment problems, refunds, pricing questions
- **System Issues**: Server downtime, accessibility problems
- **Integration Questions**: API integration, third-party connections
- **General Inquiries**: Miscellaneous support requests

### Sentiment Distribution
- **Negative**: Urgent, critical, error-related emails
- **Positive**: Thank you messages, positive feedback
- **Neutral**: General questions and clarifications

## 🎯 Key Insights

1. **Peak Support Times**: Analysis of when most emails are sent
2. **Common Issues**: Most frequent problem categories
3. **Sender Patterns**: Which users send the most support requests
4. **Response Urgency**: Identification of urgent vs. routine requests
5. **Trend Analysis**: Patterns over time

## 🔮 Future Enhancements

- **Advanced NLP**: Integration with transformers for better text analysis
- **Real-time Processing**: Live email processing and classification
- **Email Templates**: Automated response generation
- **Performance Metrics**: Response time and resolution tracking
- **Integration**: Connect with email systems and ticketing platforms

## 📝 Customization

### Adding New Features
1. Modify the `SupportEmailAnalyzer` class in `email_analysis.py`
2. Add new visualization methods
3. Update the web dashboard API endpoints

### Training Custom Models
1. Modify the `EmailClassifier` class in `ml_email_classifier.py`
2. Add new feature extraction methods
3. Experiment with different ML algorithms

### Dashboard Customization
1. Edit `templates/dashboard.html` for UI changes
2. Modify `web_dashboard.py` for new API endpoints
3. Add new chart types and visualizations

## 🤝 Contributing

Feel free to contribute by:
- Adding new analysis features
- Improving the machine learning models
- Enhancing the web dashboard
- Adding new visualizations
- Improving documentation

## 📄 License

This project is open source and available under the MIT License.

## 🆘 Support

For questions or issues:
1. Check the code comments for detailed explanations
2. Review the sample dataset structure
3. Ensure all dependencies are properly installed
4. Check Python version compatibility (3.7+)

---

**Happy Analyzing! 📊✨**
