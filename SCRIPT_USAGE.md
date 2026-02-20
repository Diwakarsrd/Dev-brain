How to Use the Automated GitHub Push Script
============================================

WHAT YOU NEED:
1. GitHub account (github.com)
2. Git installed on your computer
3. GitHub repository URL (from github.com/new)
4. GitHub personal access token OR SSH key configured

STEP 1: CREATE GITHUB REPOSITORY
================================

Go to: https://github.com/new

Fill in:
- Repository name: dev-brain
- Description: Architect-level code intelligence platform
- Visibility: Public
- Add .gitignore: Python
- License: MIT

Click "Create repository"

Copy the repository URL (looks like):
https://github.com/YOUR_USERNAME/dev-brain.git

STEP 2: GET GITHUB CREDENTIALS
==============================

OPTION A: Personal Access Token (Recommended)
1. Go to: https://github.com/settings/tokens
2. Click "Generate new token"
3. Name: dev-brain-push
4. Scopes: repo (full control)
5. Expiration: 90 days
6. Click "Generate token"
7. Copy the token (save it securely)
8. You'll use this when git asks for password

OPTION B: SSH Key
1. You'll be prompted during push
2. If not configured, go to: https://github.com/settings/keys
3. Follow GitHub's SSH setup instructions

STEP 3: MAKE SCRIPT EXECUTABLE
==============================

Open terminal and run:

chmod +x push_to_github.sh

STEP 4: RUN THE SCRIPT
=====================

In terminal, run:

bash push_to_github.sh https://github.com/YOUR_USERNAME/dev-brain.git

Replace YOUR_USERNAME with your actual GitHub username.

EXAMPLE:
bash push_to_github.sh https://github.com/john-doe/dev-brain.git

STEP 5: FOLLOW PROMPTS
======================

The script will:
1. Check for Git installation
2. Create a dev-brain directory
3. Copy all files from outputs
4. Initialize Git repository
5. Configure Git user (if needed)
6. Add all files
7. Create initial commit
8. Add GitHub remote
9. Push to GitHub

When prompted:
- Enter your name (if not configured)
- Enter your email (if not configured)
- Enter GitHub credentials when asked:
  - Username: your GitHub username
  - Password: your personal access token (NOT your GitHub password)

STEP 6: VERIFY
==============

After the script completes:
1. Go to your GitHub repository URL
2. Verify all files are there
3. Check that README.md displays
4. Confirm backend/, frontend/, tests/ folders exist

WHAT THE SCRIPT DOES
====================

1. Creates a new dev-brain/ directory
2. Copies 30+ files from outputs
3. Creates .gitignore file
4. Initializes Git repository
5. Configures Git user details
6. Stages all files for commit
7. Creates initial commit with full description
8. Adds remote GitHub repository
9. Pushes everything to GitHub

Total files: 30+
Total lines: 5,500+

TIME REQUIRED
=============

Script execution: 2-3 minutes
(Mostly waiting for GitHub to process)

TROUBLESHOOTING
===============

"Command not found: bash"
- Use: bash push_to_github.sh <url>
- Or: /bin/bash push_to_github.sh <url>

"Permission denied"
- Run: chmod +x push_to_github.sh
- Then try again

"authentication failed"
- Did you use personal access token? (Not password)
- Did you copy token correctly?
- Check token has "repo" scope
- Regenerate token if needed

"repository not found"
- Is GitHub repository created? (github.com/new)
- Is URL correct?
- Do you have access to the repository?

"fatal: destination path 'dev-brain' already exists"
- The script will ask if you want to remove it
- Say yes to continue

AFTER SUCCESSFUL PUSH
====================

1. Navigate to your GitHub repository
   https://github.com/YOUR_USERNAME/dev-brain

2. Verify everything is there:
   - README.md displays
   - backend/ folder visible
   - frontend/ folder visible
   - tests/ folder visible
   - Documentation files visible

3. Next steps:
   - Read DEPLOYMENT_GUIDE.md
   - Deploy to Vercel (frontend)
   - Deploy to Railway (backend)
   - Done in 20 minutes

ALTERNATIVE: MANUAL PUSH
========================

If the script doesn't work, do it manually:

1. Create directory:
   mkdir dev-brain
   cd dev-brain

2. Copy files:
   cp -r /mnt/user-data/outputs/* .

3. Initialize:
   git init
   git config user.name "Your Name"
   git config user.email "your@email.com"

4. Commit:
   git add .
   git commit -m "Initial commit: Dev Brain 2.0"

5. Add remote:
   git remote add origin https://github.com/YOUR_USERNAME/dev-brain.git

6. Push:
   git branch -M main
   git push -u origin main

QUESTIONS?
==========

If something goes wrong:
1. Read the error message carefully
2. Check troubleshooting section above
3. Verify GitHub URL is correct
4. Verify credentials are correct
5. Try manual push method above

All files are ready to push.
The script automates the process.
Either way, you'll get all files to GitHub.

Let's go!
