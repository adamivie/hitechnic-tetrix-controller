#!/bin/bash
# GitHub Setup Script for Linux/Mac
# Run this script to initialize git and push to GitHub

echo -e "\033[36mHiTechnic TETRIX Controller - GitHub Setup\033[0m"
echo -e "\033[36m==========================================\033[0m"
echo ""

# Check if git is installed
echo -e "\033[33mChecking for Git installation...\033[0m"
if command -v git &> /dev/null; then
    GIT_VERSION=$(git --version)
    echo -e "\033[32m✓ Git found: $GIT_VERSION\033[0m"
else
    echo -e "\033[31m✗ Git is not installed!\033[0m"
    echo -e "\033[33mPlease install Git: sudo apt-get install git\033[0m"
    exit 1
fi

echo ""
echo -e "\033[36mStep 1: Initialize Git Repository\033[0m"
echo -e "\033[36m-----------------------------------\033[0m"

# Initialize git repository
if [ -d ".git" ]; then
    echo -e "\033[32m✓ Git repository already initialized\033[0m"
else
    git init
    echo -e "\033[32m✓ Git repository initialized\033[0m"
fi

echo ""
echo -e "\033[36mStep 2: Configure Git User\033[0m"
echo -e "\033[36m-----------------------------------\033[0m"

# Get current git config
USER_NAME=$(git config user.name)
USER_EMAIL=$(git config user.email)

if [ -z "$USER_NAME" ]; then
    read -p "Enter your GitHub username: " USER_NAME
    git config user.name "$USER_NAME"
fi

if [ -z "$USER_EMAIL" ]; then
    read -p "Enter your GitHub email: " USER_EMAIL
    git config user.email "$USER_EMAIL"
fi

echo -e "\033[32m✓ Git user: $USER_NAME <$USER_EMAIL>\033[0m"

echo ""
echo -e "\033[36mStep 3: Add Files to Git\033[0m"
echo -e "\033[36m-----------------------------------\033[0m"

# Add all files
git add .
echo -e "\033[32m✓ Files added to staging area\033[0m"

# Show status
echo ""
echo -e "\033[33mGit Status:\033[0m"
git status --short

echo ""
echo -e "\033[36mStep 4: Create Initial Commit\033[0m"
echo -e "\033[36m-----------------------------------\033[0m"

# Create initial commit
git commit -m "Initial commit: HiTechnic TETRIX controller library with ArduPilot integration"
echo -e "\033[32m✓ Initial commit created\033[0m"

echo ""
echo -e "\033[36mStep 5: Create GitHub Repository\033[0m"
echo -e "\033[36m-----------------------------------\033[0m"
echo ""
echo -e "\033[33mPlease create a new repository on GitHub:\033[0m"
echo -e "1. Go to: https://github.com/new"
echo -e "2. Repository name: hitechnic-tetrix-controller"
echo -e "3. Description: Python library for HiTechnic TETRIX motor and servo controllers with ArduPilot integration"
echo -e "4. Choose Public or Private"
echo -e "5. Do NOT initialize with README, .gitignore, or license (we already have them)"
echo -e "6. Click 'Create repository'"
echo ""

read -p "Have you created the GitHub repository? (yes/no): " CONTINUE

if [ "$CONTINUE" != "yes" ] && [ "$CONTINUE" != "y" ]; then
    echo -e "\033[33mPlease create the repository first, then run this script again.\033[0m"
    exit 0
fi

echo ""
echo -e "\033[36mStep 6: Add Remote and Push\033[0m"
echo -e "\033[36m-----------------------------------\033[0m"

# Get GitHub username
read -p "Enter your GitHub username: " GITHUB_USERNAME
read -p "Enter repository name (default: hitechnic-tetrix-controller): " REPO_NAME

if [ -z "$REPO_NAME" ]; then
    REPO_NAME="hitechnic-tetrix-controller"
fi

REMOTE_URL="https://github.com/$GITHUB_USERNAME/$REPO_NAME.git"

echo ""
echo -e "\033[33mSetting remote URL: $REMOTE_URL\033[0m"

# Add remote
if git remote add origin "$REMOTE_URL" 2>/dev/null; then
    echo -e "\033[32m✓ Remote 'origin' added\033[0m"
else
    echo -e "\033[33mRemote 'origin' already exists, updating...\033[0m"
    git remote set-url origin "$REMOTE_URL"
fi

echo ""
echo -e "\033[36mStep 7: Push to GitHub\033[0m"
echo -e "\033[36m-----------------------------------\033[0m"
echo ""
echo -e "\033[33mPushing to GitHub...\033[0m"
echo -e "\033[33mYou may be prompted for your GitHub credentials.\033[0m"
echo ""

# Rename branch to main if needed
CURRENT_BRANCH=$(git rev-parse --abbrev-ref HEAD)
if [ "$CURRENT_BRANCH" != "main" ]; then
    git branch -M main
    echo -e "\033[32m✓ Branch renamed to 'main'\033[0m"
fi

# Push to GitHub
if git push -u origin main; then
    echo ""
    echo -e "\033[32m========================================\033[0m"
    echo -e "\033[32m✓ SUCCESS! Repository pushed to GitHub!\033[0m"
    echo -e "\033[32m========================================\033[0m"
    echo ""
    echo -e "\033[36mYour repository is now available at:\033[0m"
    echo -e "https://github.com/$GITHUB_USERNAME/$REPO_NAME"
    echo ""
    echo -e "\033[33mNext steps:\033[0m"
    echo -e "1. Visit your repository on GitHub"
    echo -e "2. Add topics/tags for better discoverability"
    echo -e "3. Update the README_GITHUB.md URLs with your actual repo URL"
    echo -e "4. Consider adding a banner image or logo"
    echo -e "5. Share with the community!"
    echo ""
else
    echo ""
    echo -e "\033[31m✗ Push failed!\033[0m"
    echo ""
    echo -e "\033[33mCommon solutions:\033[0m"
    echo -e "1. Make sure you have permission to push to the repository"
    echo -e "2. Check your GitHub credentials"
    echo -e "3. Try using SSH instead of HTTPS"
    echo -e "4. Run: git push -u origin main --force (if needed)"
    echo ""
fi

echo -e "\033[36mSetup script completed!\033[0m"
