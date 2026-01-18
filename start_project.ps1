# Capstone Project Activation Script (PowerShell)
# This script activates the virtual environment and sets up your workspace

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  Capstone Project Environment Setup" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Activate the virtual environment
Write-Host "Activating virtual environment 'capstone'..." -ForegroundColor Yellow
& .\capstone\Scripts\Activate.ps1

Write-Host ""
Write-Host "Virtual environment activated successfully!" -ForegroundColor Green
Write-Host ""
Write-Host "Python version:" -ForegroundColor Cyan
python --version
Write-Host ""
Write-Host "Pip version:" -ForegroundColor Cyan
pip --version
Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  Ready to work! Type 'deactivate' to exit." -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
