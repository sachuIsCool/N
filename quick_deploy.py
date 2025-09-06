#!/usr/bin/env python3
"""
Quick deployment script for Email Analytics Dashboard
This script automates the GitHub and Heroku deployment process
"""

import subprocess
import sys
import os
from pathlib import Path

def run_command(command, description):
    """Run a command and handle errors"""
    print(f"🔄 {description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✅ {description} completed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Error in {description}: {e.stderr}")
        return False

def check_git():
    """Check if git is initialized"""
    if not os.path.exists('.git'):
        print("🔄 Initializing git repository...")
        if not run_command("git init", "Git initialization"):
            return False
    return True

def check_heroku_cli():
    """Check if Heroku CLI is installed"""
    try:
        subprocess.run("heroku --version", shell=True, check=True, capture_output=True)
        return True
    except subprocess.CalledProcessError:
        print("❌ Heroku CLI not found. Please install it from: https://devcenter.heroku.com/articles/heroku-cli")
        return False

def main():
    """Main deployment function"""
    print("🚀 EMAIL ANALYTICS DASHBOARD - QUICK DEPLOY")
    print("=" * 60)
    
    # Check prerequisites
    if not check_git():
        sys.exit(1)
    
    print("\n📋 Deployment Options:")
    print("1. Deploy to GitHub only")
    print("2. Deploy to Heroku only")
    print("3. Deploy to both GitHub and Heroku")
    print("4. Exit")
    
    while True:
        try:
            choice = input("\n🎯 Enter your choice (1-4): ").strip()
            
            if choice == '1':
                deploy_to_github()
                break
            elif choice == '2':
                deploy_to_heroku()
                break
            elif choice == '3':
                deploy_to_github()
                deploy_to_heroku()
                break
            elif choice == '4':
                print("👋 Goodbye!")
                sys.exit(0)
            else:
                print("❌ Invalid choice. Please enter 1-4.")
        except KeyboardInterrupt:
            print("\n👋 Goodbye!")
            sys.exit(0)

def deploy_to_github():
    """Deploy to GitHub"""
    print("\n" + "="*60)
    print("🐙 DEPLOYING TO GITHUB")
    print("="*60)
    
    # Get repository URL
    repo_url = input("📝 Enter your GitHub repository URL (e.g., https://github.com/username/repo.git): ").strip()
    
    if not repo_url:
        print("❌ Repository URL is required")
        return False
    
    # Add all files
    if not run_command("git add .", "Adding files to git"):
        return False
    
    # Commit files
    if not run_command('git commit -m "Deploy Email Analytics Dashboard"', "Committing files"):
        return False
    
    # Add remote origin
    if not run_command(f"git remote add origin {repo_url}", "Adding remote origin"):
        return False
    
    # Push to GitHub
    if not run_command("git push -u origin main", "Pushing to GitHub"):
        return False
    
    print("✅ Successfully deployed to GitHub!")
    print(f"🌐 Your repository: {repo_url}")
    return True

def deploy_to_heroku():
    """Deploy to Heroku"""
    print("\n" + "="*60)
    print("🌐 DEPLOYING TO HEROKU")
    print("="*60)
    
    if not check_heroku_cli():
        return False
    
    # Login to Heroku
    print("🔐 Please login to Heroku...")
    if not run_command("heroku login", "Heroku login"):
        return False
    
    # Get app name
    app_name = input("📝 Enter your Heroku app name (or press Enter for auto-generated): ").strip()
    
    if app_name:
        if not run_command(f"heroku create {app_name}", f"Creating Heroku app: {app_name}"):
            return False
    else:
        if not run_command("heroku create", "Creating Heroku app"):
            return False
    
    # Add Heroku remote
    if not run_command("git remote add heroku https://git.heroku.com/$(heroku apps:info --json | jq -r '.app.name').git", "Adding Heroku remote"):
        return False
    
    # Deploy to Heroku
    if not run_command("git push heroku main", "Deploying to Heroku"):
        return False
    
    # Open the app
    if not run_command("heroku open", "Opening Heroku app"):
        return False
    
    print("✅ Successfully deployed to Heroku!")
    print("🌐 Your live dashboard is now available!")
    return True

if __name__ == "__main__":
    main()
