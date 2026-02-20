FREE DEPLOYMENT GUIDE - Dev Brain 2.0
====================================

All services used are 100% FREE with no credit card required.

---

PART 1: PUSH TO GITHUB (FREE)
=============================

GitHub is completely free.

Step 1: Create GitHub Account
- Go to https://github.com/signup
- Enter email
- Create password
- Verify email
- Done (completely free)

Step 2: Create Repository
- Go to https://github.com/new
- Repository name: dev-brain
- Description: Architect-level code intelligence
- Public (free)
- Add .gitignore: Python
- License: MIT
- Create repository

Step 3: Push Code
- Copy repository URL (https://github.com/YOUR_USERNAME/dev-brain.git)
- Run automated push script:
  bash push_to_github.sh https://github.com/YOUR_USERNAME/dev-brain.git

Done. Your code is on GitHub (free forever).

---

PART 2: FREE FRONTEND HOSTING
=============================

Option 1: Netlify (Recommended - Very Free)
============================================

Netlify is completely free for static sites and has great free tier.

Step 1: Create Netlify Account
- Go to https://netlify.com
- Click "Sign up"
- Choose "Sign up with GitHub"
- Authorize Netlify
- Done

Step 2: Connect GitHub Repository
- Click "New site from Git"
- Choose "GitHub"
- Authorize Netlify to access GitHub
- Find dev-brain repository
- Click "Install"

Step 3: Configure Build
- Build command: npm run build
- Publish directory: frontend/.next
- Click Deploy

Step 4: Done
- Your frontend is live at: https://dev-brain-[random].netlify.app
- Free SSL/TLS certificate included
- Free unlimited bandwidth
- Auto-deploys when you push to GitHub

Benefits:
- Zero cost
- Automatic HTTPS
- CDN included
- No credit card ever needed
- Unlimited bandwidth
- Can connect custom domain (free)

---

Option 2: Vercel Free Tier (Also Very Good)
===========================================

Vercel also has free tier for Next.js.

Step 1: Create Vercel Account
- Go to https://vercel.com/signup
- Sign up with GitHub
- Authorize Vercel
- Done

Step 2: Import Project
- Click "Add New"
- Select "Project"
- Find dev-brain
- Click "Import"

Step 3: Configure
- Root Directory: ./frontend
- Framework: Next.js
- Click Deploy

Step 4: Done
- Frontend is live
- Free tier includes:
  - Unlimited deployments
  - Free HTTPS
  - CDN
  - Auto-deploy on git push

---

PART 3: FREE BACKEND HOSTING
===========================

Option 1: Render.com (Completely Free)
======================================

Render has a free tier that's genuinely free.

Step 1: Create Render Account
- Go to https://render.com
- Sign up with GitHub
- Authorize Render
- Done

Step 2: Create Web Service
- Click "New +"
- Select "Web Service"
- Choose "Build and deploy from a Git repository"
- Connect GitHub
- Select dev-brain repository

Step 3: Configure Service
- Name: dev-brain-api
- Environment: Python 3
- Build command: pip install -r requirements.txt
- Start command: uvicorn main:app --host 0.0.0.0 --port 8000
- Region: Free tier (any region)
- Click "Create Web Service"

Step 4: Add Environment Variables
- Go to Environment
- Click "Add Environment Variable"
- Name: ANTHROPIC_API_KEY
- Value: Get from https://console.anthropic.com/api/keys
- Click Add

Step 5: Deploy
- Click "Deploy"
- Wait 5 minutes
- Backend is live

Backend URL: https://dev-brain-api.onrender.com

Free tier includes:
- Free web service (auto-sleeps after 15 min inactivity)
- Free PostgreSQL (optional)
- Free Redis (optional)
- Free SSL
- Free custom domain

---

Option 2: Railway.app (Also Free)
=================================

Railway has free credits.

Step 1: Create Railway Account
- Go to https://railway.app
- Sign in with GitHub
- Done

Step 2: Create Project
- Click "Create New Project"
- Select "Deploy from GitHub repo"
- Choose dev-brain
- Click "Deploy"

Step 3: Add Environment Variables
- Go to project settings
- Add ANTHROPIC_API_KEY
- Deploy

Free tier includes:
- 5 dollar free credits per month
- Plenty for testing

---

PART 4: CONNECT THEM TOGETHER
=============================

Frontend to Backend Connection:

Step 1: Get Backend URL
- From Render: https://dev-brain-api.onrender.com
- From Railway: https://dev-brain-api-production.up.railway.app

Step 2: Add to Frontend Environment
- In Netlify:
  - Site settings
  - Build & deploy
  - Environment
  - Add variable: NEXT_PUBLIC_API_URL = <backend-url>
  - Trigger redeploy

OR

- In Vercel:
  - Settings
  - Environment Variables
  - Add: NEXT_PUBLIC_API_URL = <backend-url>
  - Redeploy

Step 3: Test
- Open frontend URL
- Go to Dashboard
- Try chat interface
- Should connect to backend

---

PART 5: GET FREE ANTHROPIC API KEY
==================================

Claude API has FREE tier with good limits.

Step 1: Go to https://console.anthropic.com
Step 2: Sign up with email
Step 3: Verify email
Step 4: Go to API Keys
Step 5: Click "Create Key"
Step 6: Copy key (sk-ant-v1-...)
Step 7: Add to backend environment variables

Free tier includes:
- 5 million tokens per month
- More than enough for testing
- No credit card required to start
- Pay only if you go over

---

COMPLETE FREE SETUP
===================

Total Cost: 0 dollars

Services Used (All Free):
1. GitHub - Code hosting (free forever)
2. Netlify or Vercel - Frontend hosting (free)
3. Render or Railway - Backend hosting (free)
4. Anthropic API - AI (5M tokens free/month)

What You Get:
- Live frontend: https://dev-brain-[name].netlify.app
- Live backend: https://dev-brain-api.onrender.com
- GitHub repository
- Auto-deploy on git push
- HTTPS/SSL included
- Custom domain (optional, also free)

Total Time: 30 minutes setup

---

STEP-BY-STEP CHECKLIST
=====================

GitHub (Free Forever):
[ ] Create GitHub account
[ ] Create dev-brain repository
[ ] Push code using script
[ ] Verify files on GitHub

Frontend (Free):
[ ] Create Netlify/Vercel account
[ ] Connect GitHub repository
[ ] Configure build settings
[ ] Deploy
[ ] Get frontend URL

Backend (Free):
[ ] Create Render/Railway account
[ ] Import GitHub repository
[ ] Get API key from Anthropic
[ ] Add ANTHROPIC_API_KEY env var
[ ] Deploy
[ ] Get backend URL

Connect (Free):
[ ] Copy backend URL
[ ] Add NEXT_PUBLIC_API_URL to frontend env
[ ] Redeploy frontend
[ ] Test connection

Done:
[ ] Frontend is live
[ ] Backend is live
[ ] Chat interface works
[ ] No costs

---

RECOMMENDED COMBINATION
======================

Best free setup:

Frontend: Netlify
- Super easy
- Best performance
- Truly unlimited free
- Best CLI tools

Backend: Render.com
- Free web service
- Supports Python perfectly
- Good free tier
- Easy environment variables

Code: GitHub
- Free forever
- Industry standard
- Great ecosystem

API: Anthropic
- 5M tokens free
- No credit card
- Pay as you go

---

COSTS BREAKDOWN
===============

GitHub: $0/month (free forever)
Netlify: $0/month (free tier)
Render: $0/month (free tier)
Anthropic API: $0/month (5M tokens free)
Domain: $0 (optional, can use free .netlify.app)

TOTAL: $0/MONTH

---

IMPORTANT NOTES
===============

1. Render Backend Sleep
   - Free tier goes to sleep after 15 minutes inactivity
   - Wakes up when accessed (takes 5-10 seconds)
   - This is fine for development
   - Production: Consider upgrade (still very cheap)

2. Anthropic API Free Tier
   - 5 million tokens per month
   - Each chat message uses 100-500 tokens
   - Plenty for testing (10,000+ messages)
   - After free tier: Pay only for what you use
   - No surprise charges

3. Bandwidth
   - Netlify: Unlimited free
   - Render: Unlimited free
   - GitHub: Unlimited free

4. Database
   - Render offers free PostgreSQL
   - Not needed for this project yet
   - Can add later if needed

5. Custom Domain
   - Netlify: Can add free custom domain
   - Render: Can add free custom domain
   - Just point DNS from registrar
   - No cost

---

AFTER DEPLOYMENT
================

1. Share your live URL
   - Frontend: https://dev-brain-[name].netlify.app
   - Show it to friends/team
   - Get feedback

2. Make updates
   - Change code on your computer
   - git push origin main
   - Auto-deploys (5 minutes)

3. Monitor usage
   - Check Anthropic API usage
   - Make sure under 5M tokens/month
   - If over: Set budget alert

4. Scale up (later)
   - If you need: Upgrade backend (still cheap)
   - Add database: Render free tier
   - Add monitoring: Still free options

---

TROUBLESHOOTING FREE
====================

Frontend won't load:
- Check Netlify/Vercel build logs
- npm run build works locally?
- Check .next folder exists

Backend won't start:
- Check Render/Railway logs
- ANTHROPIC_API_KEY set?
- Python 3.11+ installed?

No connection:
- Backend URL correct?
- NEXT_PUBLIC_API_URL set?
- Redeploy frontend after changing env var
- Check browser console for CORS errors

Anthropic API quota:
- Check https://console.anthropic.com
- View usage dashboard
- Set spending limit (optional)

---

GETTING HELP
============

If something breaks:
1. Check service status page
2. Look at deployment logs
3. Verify environment variables
4. Try redeploy

Free support:
- GitHub: Lots of documentation
- Netlify: Great docs and Discord
- Render: Good documentation
- Anthropic: Good documentation and API docs

---

YOU'RE READY
===========

Everything is completely free.
No credit card needed.
No hidden costs.

What you get:
- Live production application
- World-class infrastructure
- Professional setup
- $0 cost

Follow the steps above and you'll be live in 30 minutes.

All free. All production-ready. All yours.

Let's go.
