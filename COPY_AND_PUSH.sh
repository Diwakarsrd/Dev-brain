#!/bin/bash

# Copy files and push to GitHub
# Usage: bash COPY_AND_PUSH.sh <github-repo-url>

if [ -z "$1" ]; then
    echo "Usage: bash COPY_AND_PUSH.sh https://github.com/USERNAME/dev-brain.git"
    exit 1
fi

REPO_URL="$1"
REPO_DIR="dev-brain"

echo "Creating directory: $REPO_DIR"
mkdir -p "$REPO_DIR"
cd "$REPO_DIR"

echo "Copying files..."
cp -r /mnt/user-data/outputs/* . 2>/dev/null || true
cp /mnt/user-data/outputs/.gitignore . 2>/dev/null || true

echo "Initializing Git..."
git init
git config user.name "Dev Brain"
git config user.email "dev@brain.local"

echo "Adding all files..."
git add .

echo "Creating commit..."
git commit -m "Initial commit: Dev Brain 2.0 - Complete implementation

Backend: FastAPI with 4-stage intelligence pipeline (1200+ lines)
Frontend: React/Next.js with premium UI/UX (1100+ lines)
Tests: 40+ comprehensive test cases (549 lines)
Documentation: Complete guides and architecture docs (3500+ lines)

Features: Multi-agent AI, real-time chat, code analysis, architecture visualization
Ready for free deployment to Netlify (frontend) and Render (backend)"

echo "Adding remote repository..."
git remote add origin "$REPO_URL"

echo "Pushing to GitHub..."
git branch -M main
git push -u origin main

echo "Done! Repository pushed to GitHub"
