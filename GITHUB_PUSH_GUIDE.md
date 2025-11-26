# GitHub Push Instructions

## Automated Setup (Recommended)

### Windows (PowerShell)
```powershell
cd c:\hitechnic
.\setup_github.ps1
```

### Linux/Mac (Bash)
```bash
cd /path/to/hitechnic
chmod +x setup_github.sh
./setup_github.sh
```

## Manual Setup

### 1. Initialize Git Repository
```bash
cd c:\hitechnic
git init
```

### 2. Configure Git User
```bash
git config user.name "Your Name"
git config user.email "your.email@example.com"
```

### 3. Add All Files
```bash
git add .
```

### 4. Create Initial Commit
```bash
git commit -m "Initial commit: HiTechnic TETRIX controller library with ArduPilot integration"
```

### 5. Create GitHub Repository

1. Go to https://github.com/new
2. Repository name: `hitechnic-tetrix-controller`
3. Description: `Python library for HiTechnic TETRIX motor and servo controllers with ArduPilot integration`
4. Choose **Public** or **Private**
5. **DO NOT** check "Initialize this repository with a README"
6. Click **Create repository**

### 6. Add Remote and Push

Replace `YOUR-USERNAME` with your GitHub username:

```bash
git remote add origin https://github.com/YOUR-USERNAME/hitechnic-tetrix-controller.git
git branch -M main
git push -u origin main
```

## Using SSH Instead of HTTPS (Recommended)

### 1. Generate SSH Key (if you don't have one)
```bash
ssh-keygen -t ed25519 -C "your.email@example.com"
```

### 2. Add SSH Key to GitHub
```bash
# Copy your public key
cat ~/.ssh/id_ed25519.pub

# Or on Windows
type %USERPROFILE%\.ssh\id_ed25519.pub
```

Go to GitHub → Settings → SSH and GPG keys → New SSH key → Paste key

### 3. Use SSH URL
```bash
git remote set-url origin git@github.com:YOUR-USERNAME/hitechnic-tetrix-controller.git
git push -u origin main
```

## After Pushing to GitHub

### 1. Update Repository Settings

- Add topics: `python`, `robotics`, `tetrix`, `hitechnic`, `ardupilot`, `raspberry-pi`, `i2c`
- Add a description
- Add website link (if you have one)

### 2. Update URLs in README

Replace all instances of `yourusername` in `README_GITHUB.md` with your actual GitHub username, then:

```bash
# Rename the GitHub README to be the main README
mv README.md README_ORIGINAL.md
mv README_GITHUB.md README.md

git add .
git commit -m "Update README with correct URLs"
git push
```

### 3. Create a Release

1. Go to your repository on GitHub
2. Click "Releases" → "Create a new release"
3. Tag version: `v2.0.0`
4. Release title: `HiTechnic TETRIX Controller v2.0.0`
5. Description: Describe the features
6. Click "Publish release"

## Troubleshooting

### Authentication Failed

**Using Personal Access Token:**
1. Go to GitHub → Settings → Developer settings → Personal access tokens → Tokens (classic)
2. Generate new token with `repo` scope
3. Use the token as your password when pushing

**Or use GitHub CLI:**
```bash
# Install GitHub CLI
winget install --id GitHub.cli

# Authenticate
gh auth login
```

### Permission Denied

Make sure you have write access to the repository and you're pushing to the correct URL.

### Repository Already Exists

If you already have content in the repository:
```bash
git pull origin main --rebase
git push -u origin main
```

### Large File Warning

If you get warnings about large files, add them to `.gitignore`:
```bash
echo "*.bin" >> .gitignore
echo "*.img" >> .gitignore
git add .gitignore
git commit -m "Update gitignore"
```

## Quick Commands Reference

```bash
# Check status
git status

# View commit history
git log --oneline

# View remote URL
git remote -v

# Change remote URL
git remote set-url origin NEW_URL

# Undo last commit (keep changes)
git reset --soft HEAD~1

# Pull latest changes
git pull origin main

# Push changes
git push origin main

# Create new branch
git checkout -b feature-name

# Switch branch
git checkout main
```

## Keeping Your Fork Updated

```bash
# Add upstream remote (original repo)
git remote add upstream https://github.com/original/repo.git

# Fetch updates
git fetch upstream

# Merge updates
git merge upstream/main

# Push updates to your fork
git push origin main
```
