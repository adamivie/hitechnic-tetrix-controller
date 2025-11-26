# GitHub Setup using GitHub CLI
# This script uses gh CLI to create and push the repository

Write-Host "`n" -NoNewline
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  HiTechnic TETRIX - GitHub CLI Setup  " -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Check if gh is installed and available
Write-Host "Checking GitHub CLI installation..." -ForegroundColor Yellow
$ghPath = Get-Command gh -ErrorAction SilentlyContinue
if (-not $ghPath) {
    Write-Host "Error: GitHub CLI (gh) not found in PATH" -ForegroundColor Red
    Write-Host "Please close and reopen PowerShell, then run this script again." -ForegroundColor Yellow
    exit 1
}

$ghVersion = gh --version | Select-Object -First 1
Write-Host "Success: $ghVersion" -ForegroundColor Green

# Check authentication
Write-Host ""
Write-Host "Checking GitHub authentication..." -ForegroundColor Yellow
$authStatus = gh auth status 2>&1
if ($LASTEXITCODE -ne 0) {
    Write-Host "You need to authenticate with GitHub first." -ForegroundColor Yellow
    Write-Host ""
    Write-Host "Running: gh auth login" -ForegroundColor Cyan
    Write-Host ""
    gh auth login
    
    if ($LASTEXITCODE -ne 0) {
        Write-Host ""
        Write-Host "Authentication failed. Please try again." -ForegroundColor Red
        exit 1
    }
}

Write-Host "Success: Authenticated with GitHub" -ForegroundColor Green

# Initialize git if needed
Write-Host ""
Write-Host "Step 1: Initialize Git Repository" -ForegroundColor Cyan
Write-Host "-----------------------------------" -ForegroundColor Cyan
if (Test-Path ".git") {
    Write-Host "Git repository already initialized" -ForegroundColor Gray
} else {
    git init
    Write-Host "Success: Git repository initialized" -ForegroundColor Green
}

# Add all files
Write-Host ""
Write-Host "Step 2: Add Files" -ForegroundColor Cyan
Write-Host "-----------------------------------" -ForegroundColor Cyan
git add .
Write-Host "Success: Files staged for commit" -ForegroundColor Green

# Create initial commit
Write-Host ""
Write-Host "Step 3: Create Initial Commit" -ForegroundColor Cyan
Write-Host "-----------------------------------" -ForegroundColor Cyan

# Check if there's already a commit
$hasCommits = git rev-parse HEAD 2>$null
if ($hasCommits) {
    Write-Host "Repository already has commits" -ForegroundColor Gray
} else {
    git commit -m "Initial commit: HiTechnic TETRIX controller library with ArduPilot integration"
    if ($LASTEXITCODE -eq 0) {
        Write-Host "Success: Initial commit created" -ForegroundColor Green
    } else {
        Write-Host "Note: Nothing to commit (working tree clean)" -ForegroundColor Gray
    }
}

# Get repository details
Write-Host ""
Write-Host "Step 4: Create GitHub Repository" -ForegroundColor Cyan
Write-Host "-----------------------------------" -ForegroundColor Cyan
Write-Host ""

$repoName = Read-Host "Enter repository name (default: hitechnic-tetrix-controller)"
if (-not $repoName) {
    $repoName = "hitechnic-tetrix-controller"
}

$repoDesc = "Python library for HiTechnic TETRIX motor and servo controllers with ArduPilot integration"

Write-Host ""
$visibility = Read-Host "Make repository public or private? (public/private, default: public)"
if (-not $visibility -or $visibility -eq "public") {
    $visibilityFlag = "--public"
    $visibilityText = "Public"
} else {
    $visibilityFlag = "--private"
    $visibilityText = "Private"
}

Write-Host ""
Write-Host "Creating $visibilityText repository: $repoName" -ForegroundColor Yellow
Write-Host "Description: $repoDesc" -ForegroundColor Gray

# Create repository and push
gh repo create $repoName --source=. --description="$repoDesc" $visibilityFlag --push

if ($LASTEXITCODE -eq 0) {
    Write-Host ""
    Write-Host "========================================" -ForegroundColor Green
    Write-Host "  SUCCESS! Repository created & pushed  " -ForegroundColor Green
    Write-Host "========================================" -ForegroundColor Green
    Write-Host ""
    
    # Get the repository URL
    $repoUrl = gh repo view --json url -q .url
    
    Write-Host "Your repository:" -ForegroundColor Cyan
    Write-Host $repoUrl -ForegroundColor White
    Write-Host ""
    
    Write-Host "Next steps:" -ForegroundColor Yellow
    Write-Host "1. View your repo: gh repo view --web" -ForegroundColor White
    Write-Host "2. Add topics/tags on GitHub for discoverability" -ForegroundColor White
    Write-Host "3. Update README_GITHUB.md URLs with your actual repo URL" -ForegroundColor White
    Write-Host "4. Share with the community!" -ForegroundColor White
    Write-Host ""
    
    $openBrowser = Read-Host "Open repository in browser? (y/n)"
    if ($openBrowser -eq "y" -or $openBrowser -eq "yes") {
        gh repo view --web
    }
    
} else {
    Write-Host ""
    Write-Host "Failed to create repository" -ForegroundColor Red
    Write-Host ""
    Write-Host "Common issues:" -ForegroundColor Yellow
    Write-Host "- Repository name already exists (try a different name)" -ForegroundColor White
    Write-Host "- Authentication expired (run: gh auth login)" -ForegroundColor White
    Write-Host "- Network connectivity issues" -ForegroundColor White
    Write-Host ""
    Write-Host "You can also create the repository manually:" -ForegroundColor Yellow
    Write-Host "  gh repo create" -ForegroundColor White
    exit 1
}

Write-Host ""
Write-Host "Setup completed!" -ForegroundColor Cyan
