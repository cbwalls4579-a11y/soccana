#!/bin/bash
# Script to set up GitHub token

echo "=========================================="
echo "GitHub Token Setup"
echo "=========================================="
echo ""

echo "Method 1: Push and enter token when prompted (Recommended)"
echo "-----------------------------------------------------------"
echo "Run: git push -u origin main"
echo "When prompted:"
echo "  Username: cbwalls4579-a11y"
echo "  Password: <paste your token here>"
echo ""
echo "The token will be saved automatically!"
echo ""

echo "=========================================="
echo ""

echo "Method 2: Set token in URL (Less Secure)"
echo "-----------------------------------------------------------"
echo "git remote set-url origin https://YOUR_TOKEN@github.com/cbwalls4579-a11y/soccana.git"
echo ""

echo "=========================================="
echo ""

echo "Method 3: Use GIT_ASKPASS (For scripts)"
echo "-----------------------------------------------------------"
echo "export GIT_ASKPASS=echo"
echo "export GIT_USERNAME=cbwalls4579-a11y"
echo "export GIT_PASSWORD=your_token_here"
echo ""

echo "=========================================="
echo ""

echo "Ready to push? Run:"
echo "  git push -u origin main"
echo ""
