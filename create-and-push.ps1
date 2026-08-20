# PowerShell script to push to GitHub (Windows Version)
Write-Host "Initializing Git..." -ForegroundColor Cyan
git init
git add .
git commit -m "🚀 Initial commit: Launched Omni-Lang-Templates"
Write-Host "Publishing to GitHub..." -ForegroundColor Cyan
gh repo create Omni-Lang-Templates --public --source=. --remote=origin --push
Write-Host "✅ Project successfully published to GitHub!" -ForegroundColor Green
