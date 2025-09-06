#!/usr/bin/env python3
"""
Main script to run all analysis components
Run this script to execute the complete email analysis suite
"""

import subprocess
import sys
import os
from pathlib import Path

def check_dependencies():
    """Check if required packages are installed"""
    required_packages = [
        'pandas', 'numpy', 'matplotlib', 'seaborn', 
        'scikit-learn', 'plotly', 'wordcloud', 'flask'
    ]
    
    missing_packages = []
    
    for package in required_packages:
        try:
            __import__(package)
        except ImportError:
            missing_packages.append(package)
    
    if missing_packages:
        print("❌ Missing required packages:")
        for package in missing_packages:
            print(f"   - {package}")
        print("\n💡 Install missing packages with:")
        print("   pip install -r requirements.txt")
        return False
    
    print("✅ All required packages are installed")
    return True

def check_csv_file():
    """Check if CSV file exists"""
    csv_file = "68b1acd44f393_Sample_Support_Emails_Dataset.csv"
    if not os.path.exists(csv_file):
        print(f"❌ CSV file not found: {csv_file}")
        return False
    
    print(f"✅ CSV file found: {csv_file}")
    return True

def run_basic_analysis():
    """Run the basic email analysis"""
    print("\n" + "="*60)
    print("🔍 RUNNING BASIC EMAIL ANALYSIS")
    print("="*60)
    
    try:
        from email_analysis import SupportEmailAnalyzer
        analyzer = SupportEmailAnalyzer('68b1acd44f393_Sample_Support_Emails_Dataset.csv')
        analyzer.generate_report()
        print("\n✅ Basic analysis completed successfully!")
        return True
    except Exception as e:
        print(f"❌ Error in basic analysis: {e}")
        return False

def run_ml_classification():
    """Run the machine learning classification"""
    print("\n" + "="*60)
    print("🤖 RUNNING MACHINE LEARNING CLASSIFICATION")
    print("="*60)
    
    try:
        from ml_email_classifier import EmailClassifier
        classifier = EmailClassifier('68b1acd44f393_Sample_Support_Emails_Dataset.csv')
        results = classifier.train_models()
        classifier.save_model()
        print("\n✅ Machine learning classification completed successfully!")
        return True
    except Exception as e:
        print(f"❌ Error in ML classification: {e}")
        return False

def run_web_dashboard():
    """Run the web dashboard"""
    print("\n" + "="*60)
    print("🌐 STARTING WEB DASHBOARD")
    print("="*60)
    
    print("📊 Dashboard will be available at: http://localhost:5000")
    print("🔄 Press Ctrl+C to stop the dashboard")
    
    try:
        from web_dashboard import app
        app.run(debug=False, host='0.0.0.0', port=5000)
    except KeyboardInterrupt:
        print("\n✅ Dashboard stopped by user")
        return True
    except Exception as e:
        print(f"❌ Error starting dashboard: {e}")
        return False

def main():
    """Main function to run all components"""
    print("🚀 SUPPORT EMAIL ANALYTICS SUITE")
    print("="*60)
    
    # Check prerequisites
    if not check_dependencies():
        sys.exit(1)
    
    if not check_csv_file():
        sys.exit(1)
    
    print("\n📋 Available options:")
    print("1. Run basic analysis only")
    print("2. Run ML classification only")
    print("3. Start web dashboard only")
    print("4. Run everything (recommended)")
    print("5. Exit")
    
    while True:
        try:
            choice = input("\n🎯 Enter your choice (1-5): ").strip()
            
            if choice == '1':
                run_basic_analysis()
                break
            elif choice == '2':
                run_ml_classification()
                break
            elif choice == '3':
                run_web_dashboard()
                break
            elif choice == '4':
                print("\n🔄 Running complete analysis suite...")
                if run_basic_analysis() and run_ml_classification():
                    print("\n✅ All analysis completed! Starting dashboard...")
                    run_web_dashboard()
                break
            elif choice == '5':
                print("👋 Goodbye!")
                sys.exit(0)
            else:
                print("❌ Invalid choice. Please enter 1-5.")
        except KeyboardInterrupt:
            print("\n👋 Goodbye!")
            sys.exit(0)
        except Exception as e:
            print(f"❌ Error: {e}")

if __name__ == "__main__":
    main()
