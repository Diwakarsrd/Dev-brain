# Dev Brain 2.0 — GitHub & Vercel Deployment Guide

## 🚀 Complete Step-by-Step Guide

---

## PART 1: PUSH TO GITHUB

### Step 1.1: Create GitHub Repository

**Option A: Via GitHub Web Interface**

1. Go to [github.com/new](https://github.com/new)
2. Repository name: `dev-brain` (or your choice)
3. Description: "Architect-level code intelligence platform"
4. **Choose: Public** (for better SEO and portfolio)
5. **Check: Add .gitignore** → Select "Python"
6. **Check: Add a README.md** (optional, we have one)
7. **License: MIT**
8. Click **Create repository**

**Option B: Via GitHub CLI**

```bash
# Install GitHub CLI from https://cli.github.com/
gh repo create dev-brain \
  --public \
  --source=. \
  --remote=origin \
  --push
```

### Step 1.2: Clone the Repository to Your Machine

```bash
# Navigate to where you want the project
cd ~/projects

# Clone your newly created repo
git clone https://github.com/YOUR_USERNAME/dev-brain.git
cd dev-brain
```

### Step 1.3: Add All Your Files

```bash
# Copy all files from outputs to your local repo
cp -r /mnt/user-data/outputs/* ~/projects/dev-brain/

# Verify files are there
ls -la ~/projects/dev-brain/
```

### Step 1.4: Create .gitignore

```bash
cat > .gitignore << 'EOF'
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
env/
venv/
ENV/
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
*.egg-info/
.installed.cfg
*.egg

# Node
node_modules/
npm-debug.log
yarn-error.log
.next/
out/
.vercel/
.env.local
.env.*.local

# IDE
.vscode/
.idea/
*.swp
*.swo
*~
.DS_Store

# Environment
.env
.env.local
.env.*.local

# Database
*.db
*.sqlite
*.sqlite3

# Cache
.cache/
*.cache

# Logs
logs/
*.log

# OS
.DS_Store
Thumbs.db

# Build
/dist
/build
EOF
```

### Step 1.5: Configure Git User (First Time Only)

```bash
# Set your git identity
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"

# Verify
git config --global user.name
git config --global user.email
```

### Step 1.6: Create Initial Commit

```bash
# Add all files
git add .

# Check what will be committed
git status

# Create initial commit
git commit -m "Initial commit: Dev Brain 2.0 full implementation

- Backend: FastAPI with 4-stage intelligence pipeline
- Frontend: React/Next.js with premium UI/UX
- Tests: 40+ comprehensive test cases
- Docs: Complete documentation and deployment guides"
```

### Step 1.7: Push to GitHub

```bash
# Push to main branch
git branch -M main
git push -u origin main

# Verify (go to https://github.com/YOUR_USERNAME/dev-brain)
```

### Step 1.8: Create Additional Branches (Optional but Recommended)

```bash
# Create development branch
git checkout -b develop
git push -u origin develop

# Create staging branch
git checkout -b staging
git push -u origin staging

# Back to main
git checkout main
```

---

## PART 2: SETUP VERCEL

### Step 2.1: Create Vercel Account

1. Go to [vercel.com](https://vercel.com)
2. Click **Sign Up**
3. Choose: **Continue with GitHub**
4. Authorize Vercel to access your GitHub account
5. Complete registration

### Step 2.2: Create Vercel Project

**Method 1: Via Web Dashboard (Easier)**

1. Dashboard → **Add New** → **Project**
2. Find **dev-brain** repository
3. Click **Import**
4. Configure (see Step 2.3)

**Method 2: Via CLI**

```bash
# Install Vercel CLI
npm i -g vercel

# Login to Vercel
vercel login

# Deploy from your project directory
cd ~/projects/dev-brain
vercel
```

### Step 2.3: Configure Vercel Project

**Framework Preset**: Next.js
**Root Directory**: `./frontend`
**Build Command**: `npm run build`
**Output Directory**: `.next`
**Install Command**: `npm install`

**Environment Variables**: (Add these in Vercel dashboard)

```
NEXT_PUBLIC_API_URL=https://dev-brain-api.railway.app
```

(We'll get the Railway URL in Part 3)

### Step 2.4: Project Settings (Optional but Recommended)

1. **Go to Project Settings**
2. **Domains** → Add custom domain (optional)
   - Example: `dev-brain.yourcompany.com`
3. **Git** → Set production branch to `main`
4. **Deployment Protection** → Enable for production
5. **Analytics** → Enable to track performance

---

## PART 3: DEPLOY BACKEND TO RAILWAY

Railway is perfect for deploying FastAPI backend.

### Step 3.1: Create Railway Account

1. Go to [railway.app](https://railway.app)
2. Click **Start Project**
3. Sign up with GitHub
4. Authorize Railway

### Step 3.2: Create Railway Project

1. Click **Create New Project**
2. Choose: **Deploy from GitHub repo**
3. Find **dev-brain** repository
4. Select branch: `main`
5. Click **Deploy**

### Step 3.3: Configure Railway Backend

1. **Settings** → **Environment**
2. Add environment variables:

```
PYTHONUNBUFFERED=1
ANTHROPIC_API_KEY=sk-your-actual-key-here
```

3. Click **Deploy**

### Step 3.4: Get API URL

1. Go to **Deployments** tab
2. Find the deployment URL (looks like: `https://dev-brain-api-production.up.railway.app`)
3. Copy it

### Step 3.5: Update Vercel Environment Variable

1. Go to Vercel Dashboard
2. Project Settings → **Environment Variables**
3. Update `NEXT_PUBLIC_API_URL` with Railway URL
4. **Deploy** will trigger automatically

### Step 3.6: Configure Railway Healthcheck (Optional)

```bash
# In railway.app dashboard:
# Settings → Networking → Health Check
# Path: /api/health
# Port: 8000
```

---

## PART 4: MANUAL SETUP (If Using Railway/Render)

### Option A: Using Railway (Recommended)

**Backend Dockerfile is already configured:**

```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
EXPOSE 8000
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

**Railway will automatically:**
- Detect Dockerfile
- Build image
- Deploy
- Assign URL

### Option B: Using Render.com

1. Go to [render.com](https://render.com)
2. Click **New** → **Web Service**
3. Connect GitHub repository
4. **Name**: dev-brain-api
5. **Environment**: Python 3
6. **Build Command**: `pip install -r requirements.txt`
7. **Start Command**: `uvicorn main:app --host 0.0.0.0 --port 8000`
8. Add environment variables
9. Click **Create Web Service**

---

## PART 5: ENVIRONMENT VARIABLES SETUP

### Frontend (.env.local in frontend/)

Create `.env.local` in `frontend/` directory:

```bash
# API URL (change based on environment)
NEXT_PUBLIC_API_URL=http://localhost:8000  # Local
# OR
NEXT_PUBLIC_API_URL=https://dev-brain-api.railway.app  # Production
```

### Backend (Set in Railway/Render Dashboard)

```
ANTHROPIC_API_KEY=sk-ant-v1-xxxxxxxxxxxx
PYTHONUNBUFFERED=1
LOG_LEVEL=INFO
```

**To get your Anthropic API key:**
1. Go to [console.anthropic.com](https://console.anthropic.com)
2. Click **API Keys**
3. **Create New Key**
4. Copy the key
5. Add to Railway/Render environment variables

---

## PART 6: GITHUB ACTIONS (CI/CD - Optional but Recommended)

Create `.github/workflows/deploy.yml`:

```bash
mkdir -p .github/workflows
```

```yaml
name: Deploy to Vercel and Railway

on:
  push:
    branches: [ main, develop ]
  pull_request:
    branches: [ main ]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      
      - name: Set up Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.11'
      
      - name: Install backend dependencies
        run: |
          pip install -r backend/requirements.txt
          pip install pytest
      
      - name: Run backend tests
        run: pytest backend/tests/
      
      - name: Set up Node.js
        uses: actions/setup-node@v3
        with:
          node-version: '18'
      
      - name: Install frontend dependencies
        run: cd frontend && npm ci
      
      - name: Build frontend
        run: cd frontend && npm run build

  deploy:
    needs: test
    runs-on: ubuntu-latest
    if: github.ref == 'refs/heads/main'
    
    steps:
      - uses: actions/checkout@v3
      
      - name: Deploy to Vercel
        uses: amondnet/vercel-action@v20
        with:
          vercel-token: ${{ secrets.VERCEL_TOKEN }}
          github-token: ${{ secrets.GITHUB_TOKEN }}
          vercel-org-id: ${{ secrets.VERCEL_ORG_ID }}
          vercel-project-id: ${{ secrets.VERCEL_PROJECT_ID }}
          working-directory: ./frontend
```

**To set up GitHub Actions:**

1. **Get Vercel Tokens:**
   - Go to [vercel.com/account/tokens](https://vercel.com/account/tokens)
   - Create **VERCEL_TOKEN**

2. **Get Vercel IDs:**
   - In Vercel dashboard, project settings
   - Copy **Project ID** and **Org ID**

3. **Add to GitHub Secrets:**
   - Go to repo → Settings → Secrets and variables → Actions
   - Add:
     - `VERCEL_TOKEN`: Your Vercel token
     - `VERCEL_ORG_ID`: Your org ID
     - `VERCEL_PROJECT_ID`: Your project ID

---

## PART 7: PRODUCTION CHECKLIST

Before deploying to production:

- [ ] All environment variables set (ANTHROPIC_API_KEY, etc.)
- [ ] GitHub repository created and files pushed
- [ ] Vercel project created and connected
- [ ] Railway project created for backend
- [ ] Backend API URL configured in Vercel
- [ ] Frontend builds successfully
- [ ] Backend starts without errors
- [ ] Health check endpoint working (/api/health)
- [ ] Custom domain set up (optional)
- [ ] Monitoring/logging configured
- [ ] Database connection verified (if using)
- [ ] Tests passing locally

---

## PART 8: POST-DEPLOYMENT VERIFICATION

### Test Frontend

```bash
# Frontend should be live at:
https://dev-brain-staging.vercel.app  # Preview
# or
https://dev-brain.yourdomain.com  # Custom domain

# Check:
# 1. Landing page loads
# 2. Navigation works
# 3. Dashboard displays
# 4. Chat interface functional
```

### Test Backend

```bash
# Backend URL from Railway:
# https://dev-brain-api-production.up.railway.app

# Test health check:
curl https://dev-brain-api-production.up.railway.app/api/health

# Expected response:
# {"status":"ok","repos":0}
```

### Test API Integration

```bash
# Frontend should connect to backend
# Check browser console (F12) for:
# - No CORS errors
# - API calls successful (200 status)
# - Chat working with AI responses
```

---

## PART 9: CUSTOM DOMAIN (OPTIONAL)

### Using Vercel Custom Domain

1. **Buy domain**: Namecheap, GoDaddy, Cloudflare, etc.
2. **In Vercel Dashboard:**
   - Project Settings → **Domains**
   - Enter your domain
   - Choose DNS provider setup
3. **Add DNS records** based on Vercel's instructions
4. **Wait 24-48 hours** for DNS propagation

### Using Cloudflare (Recommended)

1. **Create Cloudflare account** at [cloudflare.com](https://cloudflare.com)
2. **Add your domain**
3. **Change nameservers** at your registrar
4. **In Cloudflare:**
   - DNS → Add Record
   - Type: CNAME
   - Name: `@` or subdomain
   - Content: Your Vercel URL
5. **SSL/TLS → Full (strict)**

---

## PART 10: MONITORING & DEBUGGING

### Vercel Monitoring

1. **Dashboard → Deployments** - View deployment history
2. **Analytics** - Track performance metrics
3. **Logs** - Click deployment to see logs
4. **Monitoring** - Set up alerts

### Railway Monitoring

1. **Deployments** - View active deployment
2. **Logs** - Real-time logs
3. **Metrics** - CPU, memory, network usage
4. **Healthchecks** - Endpoint status

### Common Issues & Fixes

**Issue: "CORS error" in browser console**
- Solution: Check `NEXT_PUBLIC_API_URL` matches backend URL
- Check backend has CORS enabled in `main.py`

**Issue: "API not responding" (504 Gateway Timeout)**
- Solution: Backend may be sleeping (Railway free tier)
- Keep-alive: Set up healthcheck endpoint

**Issue: Environment variables not working**
- Solution: Restart deployment after updating env vars
- Verify variable names (case-sensitive)

**Issue: Build fails on Vercel**
- Solution: Check `npm run build` works locally
- Check `next.config.js` for errors
- View Vercel build logs for details

---

## PART 11: CONTINUOUS DEPLOYMENT WORKFLOW

### Local Development

```bash
# Start local development
docker-compose up

# Make changes
# Test locally

# Commit changes
git add .
git commit -m "Feature: Add new capability"

# Push to develop branch
git push origin develop
```

### Deploy to Staging

```bash
# Create pull request: develop → main
# GitHub Actions runs tests automatically
# If tests pass → Create PR

# Merge to staging branch for testing
git checkout staging
git pull origin main
git push origin staging
```

### Deploy to Production

```bash
# Merge to main branch
git checkout main
git merge staging
git push origin main

# GitHub Actions automatically:
# 1. Runs tests
# 2. Builds frontend
# 3. Deploys to Vercel
# 4. Deploys to Railway (if configured)

# Watch deployment progress in:
# - GitHub Actions
# - Vercel Dashboard
# - Railway Dashboard
```

---

## PART 12: QUICK REFERENCE COMMANDS

### Git Commands

```bash
# Clone repo
git clone https://github.com/YOUR_USERNAME/dev-brain.git
cd dev-brain

# Check status
git status

# Add changes
git add .

# Commit
git commit -m "Your message"

# Push
git push origin main

# Pull latest
git pull origin main

# Create branch
git checkout -b feature/new-feature
git push -u origin feature/new-feature
```

### Vercel Commands (CLI)

```bash
# Install
npm i -g vercel

# Login
vercel login

# Deploy
vercel

# Deploy to production
vercel --prod

# View logs
vercel logs

# Environment variables
vercel env ls
```

### Railway Commands (CLI)

```bash
# Install
npm i -g @railway/cli

# Login
railway login

# View deployments
railway status

# View logs
railway logs

# Deploy
railway up
```

---

## FINAL CHECKLIST

- [ ] GitHub repo created
- [ ] All files pushed to GitHub
- [ ] `.gitignore` configured
- [ ] Vercel account created
- [ ] Vercel project created from GitHub
- [ ] Railway account created
- [ ] Railway backend deployed
- [ ] Environment variables set (ANTHROPIC_API_KEY)
- [ ] Frontend URL in Vercel working
- [ ] Backend URL in Railway working
- [ ] Frontend API connection working
- [ ] GitHub Actions configured (optional)
- [ ] Custom domain set up (optional)
- [ ] Monitoring enabled
- [ ] Team members invited (if needed)

---

## TROUBLESHOOTING

### "Cannot find module" error

```bash
# Clear cache and reinstall
npm cache clean --force
rm -rf node_modules
npm install
```

### Port already in use (8000)

```bash
# Find process using port
lsof -i :8000

# Kill process
kill -9 <PID>
```

### Docker issues

```bash
# Remove all containers
docker-compose down

# Rebuild
docker-compose build --no-cache

# Start again
docker-compose up
```

### Frontend not connecting to backend

```bash
# Check NEXT_PUBLIC_API_URL
echo $NEXT_PUBLIC_API_URL

# Test backend is running
curl http://localhost:8000/api/health

# Check browser console (F12) for CORS errors
```

---

## NEXT STEPS

1. **Today**: Push to GitHub + Deploy to Vercel/Railway
2. **Tomorrow**: Set up custom domain + monitoring
3. **This Week**: Configure GitHub Actions + CI/CD
4. **This Month**: Gather user feedback + iterate

---

## SUPPORT

- **Vercel Docs**: [vercel.com/docs](https://vercel.com/docs)
- **Railway Docs**: [railway.app/docs](https://railway.app/docs)
- **GitHub Docs**: [docs.github.com](https://docs.github.com)
- **Next.js Docs**: [nextjs.org/docs](https://nextjs.org/docs)
- **FastAPI Docs**: [fastapi.tiangolo.com](https://fastapi.tiangolo.com)

---

**You're ready to deploy!** 🚀
