# Dev Brain 2.0 - Quick Deployment Checklist

## FASTEST WAY (15 minutes)

### STEP 1: Setup GitHub (5 min)

```bash
# 1. Create repo at github.com/new
#    - Name: dev-brain
#    - Public
#    - Add .gitignore (Python)
#    - MIT License

# 2. Clone to your machine
cd ~/projects
git clone https://github.com/YOUR_USERNAME/dev-brain.git
cd dev-brain

# 3. Copy files
cp -r /path/to/outputs/* .

# 4. Configure git (first time only)
git config --global user.name "Your Name"
git config --global user.email "you@example.com"

# 5. Push to GitHub
git add .
git commit -m "Initial commit: Dev Brain 2.0 production release"
git push -u origin main
```

**✓ GitHub is live!** https://github.com/YOUR_USERNAME/dev-brain

---

### STEP 2: Deploy Frontend to Vercel (5 min)

```bash
# 1. Go to vercel.com
# 2. Click "Add New" → "Project"
# 3. Select "dev-brain" repository
# 4. Click "Import"

# Configuration (auto-detected):
# Framework: Next.js
# Root Directory: ./frontend
# Build Command: npm run build
# Output: .next
```

**✓ Frontend is live!** https://dev-brain.vercel.app

---

### STEP 3: Deploy Backend to Railway (5 min)

```bash
# 1. Go to railway.app
# 2. Click "Create New Project"
# 3. Select "Deploy from GitHub repo"
# 4. Find and select dev-brain
# 5. Click "Deploy"

# Environment Variables (in Railway):
ANTHROPIC_API_KEY=sk-ant-xxxxxxxxxxxx
PYTHONUNBUFFERED=1
```

**Wait ~2 minutes for deployment...**

**✓ Backend is live!** https://dev-brain-api-production.up.railway.app

---

### STEP 4: Connect Frontend to Backend (1 min)

```bash
# 1. Copy Railway API URL

# 2. In Vercel Dashboard:
#    Settings → Environment Variables
#    NEXT_PUBLIC_API_URL = https://dev-brain-api-production.up.railway.app
#    Click "Save"

# 3. Vercel auto-redeploys
# 4. Test at https://dev-brain.vercel.app
```

**✓ Everything is connected!** 🎉

---

## 📋 COMPLETE CHECKLIST

### Before Starting
- [ ] GitHub account created
- [ ] Vercel account created  
- [ ] Railway account created
- [ ] ANTHROPIC_API_KEY ready
- [ ] Git installed on machine
- [ ] Node.js 18+ installed

### GitHub Setup
- [ ] Repository created on github.com/new
- [ ] Repository cloned locally
- [ ] Files copied to local directory
- [ ] .gitignore created
- [ ] Initial commit created
- [ ] Pushed to main branch
- [ ] Repository visible on GitHub

### Vercel Setup
- [ ] Vercel account created
- [ ] GitHub connected to Vercel
- [ ] Project imported from GitHub
- [ ] Build settings configured (Next.js, ./frontend)
- [ ] Build successful (check Deployments)
- [ ] Frontend URL live
- [ ] Environment variables added
- [ ] Redeploy triggered

### Railway Setup
- [ ] Railway account created
- [ ] GitHub connected to Railway
- [ ] Project created from GitHub
- [ ] ANTHROPIC_API_KEY added
- [ ] Build successful
- [ ] Backend URL obtained
- [ ] Health check working (/api/health)

### Integration
- [ ] Backend URL copied
- [ ] NEXT_PUBLIC_API_URL updated in Vercel
- [ ] Vercel redeployed
- [ ] Frontend connects to backend
- [ ] Chat interface working
- [ ] No CORS errors in console

### Final Testing
- [ ] Landing page loads
- [ ] Dashboard displays
- [ ] Chat interface responds
- [ ] Code analysis works
- [ ] All features functional

---

## 🔑 REQUIRED KEYS & TOKENS

**1. ANTHROPIC_API_KEY**
- Get from: [console.anthropic.com](https://console.anthropic.com)
- Path: API Keys → Create New Key
- Format: `sk-ant-v1-...`
- Add to: Railway environment variables

**2. GitHub Personal Access Token** (Optional, for CLI)
- Get from: [github.com/settings/tokens](https://github.com/settings/tokens)
- Scopes: repo, read:repo_hook
- Add to: Deploy script

**3. Vercel Token** (Optional, for CLI)
- Get from: [vercel.com/account/tokens](https://vercel.com/account/tokens)
- Type: Scoped Token or Personal
- Add to: Vercel CLI

---

## 🚀 ENVIRONMENT VARIABLES

### Vercel (Frontend)
```
NEXT_PUBLIC_API_URL=https://your-railway-url.railway.app
```

### Railway (Backend)
```
ANTHROPIC_API_KEY=sk-ant-v1-xxxx...
PYTHONUNBUFFERED=1
LOG_LEVEL=INFO
```

---

## 🔗 USEFUL URLS

After deployment, you'll have:

```
Frontend:  https://dev-brain.vercel.app
Backend:   https://dev-brain-api-production.up.railway.app
GitHub:    https://github.com/YOUR_USERNAME/dev-brain
Vercel:    https://vercel.com/dashboard/dev-brain
Railway:   https://railway.app/project/dev-brain
```

---

## ✅ VERIFICATION

### Test Frontend Loading
```bash
curl https://dev-brain.vercel.app
# Should return HTML
```

### Test Backend Health
```bash
curl https://dev-brain-api-production.up.railway.app/api/health
# Should return: {"status":"ok","repos":0}
```

### Test Connection
Open browser console (F12) at https://dev-brain.vercel.app
- Should see no CORS errors
- Chat should load with "Ask Architect" interface

---

## 🆘 TROUBLESHOOTING

### "Build failed" on Vercel
1. Check: `cd frontend && npm run build` (works locally?)
2. View Vercel build logs
3. Check Node.js version (18+ required)
4. Clear cache: Vercel Settings → Deployments → Clear

### "API not responding"
1. Check Railway deployment status
2. Check ANTHROPIC_API_KEY is set
3. View Railway logs
4. Restart deployment

### "CORS error" in browser console
1. Verify NEXT_PUBLIC_API_URL in Vercel env vars
2. Check backend is running (`curl /api/health`)
3. Ensure Railway URL is correct
4. Redeploy frontend

### "Module not found" error
1. Check package.json has all dependencies
2. Run: `npm install`
3. Check node_modules exists
4. Clear node cache: `npm cache clean --force`

---

## 📱 TESTING CHECKLIST

- [ ] Landing page hero loads
- [ ] Feature cards display
- [ ] "Connect GitHub" button clickable
- [ ] Dashboard page loads
- [ ] File explorer shows
- [ ] Chat interface visible
- [ ] Send message works
- [ ] No console errors (F12)
- [ ] Mobile responsive (F12 → Toggle device)
- [ ] Dark mode displays correctly

---

## 📊 MONITORING

### Vercel Dashboard
- Deployments → View latest
- Analytics → Performance metrics
- Logs → Real-time debugging

### Railway Dashboard
- Deployments → View status
- Logs → Real-time output
- Metrics → CPU/Memory usage

### GitHub
- Actions → See CI/CD runs
- Deployments → Linked deployments
- Settings → Protect main branch

---

## 🎯 NEXT STEPS (After Deployment)

1. **Share with Team**
   ```bash
   git remote add team https://github.com/team/dev-brain.git
   git push team main
   ```

2. **Setup Custom Domain** (Optional)
   - Buy domain (Namecheap, GoDaddy)
   - Vercel Settings → Domains
   - Add DNS records
   - Wait 24-48 hours

3. **Enable GitHub Actions** (CI/CD)
   - Copy CI/CD workflow file
   - Push to .github/workflows/
   - GitHub auto-runs tests on push

4. **Add Team Members**
   - GitHub → Settings → Collaborators
   - Vercel → Team settings
   - Railway → Team

5. **Setup Monitoring**
   - Vercel Analytics
   - Railway Metrics
   - GitHub Notifications

---

## 💡 TIPS & TRICKS

**Auto-deploy on Git Push:**
- Already configured! Push to main → Vercel auto-deploys

**Rollback to Previous Version:**
- Vercel: Deployments → Click previous → Click "Promote to Production"
- Railway: Deployments → Select previous → "Revert"

**Test API Locally Before Deploying:**
```bash
docker-compose up
curl http://localhost:8000/api/health
```

**View Logs in Real-time:**
```bash
# Vercel
vercel logs <project-name> --tail

# Railway
railway logs --tail
```

**Update Code After Deployment:**
```bash
# Make changes locally
git add .
git commit -m "Fix: something"
git push origin main
# Auto-deploys to Vercel + Railway
```

---

## 🎉 YOU'RE DONE!

Your Dev Brain 2.0 is now:
- ✅ On GitHub (version control)
- ✅ Running on Vercel (frontend)
- ✅ Running on Railway (backend)
- ✅ Accessible worldwide
- ✅ Auto-deploys on git push
- ✅ Production-ready

**Share your deployment with the world!** 🚀

---

## 📖 DOCUMENTATION LINKS

- **Full Deployment Guide**: GITHUB_VERCEL_DEPLOYMENT.md
- **Project README**: README.md
- **Quick Start**: QUICKSTART.md
- **Architecture**: DEV_BRAIN_ARCHITECTURE.md
- **UI/UX Guide**: DESIGN_SYSTEM.md

---

**Questions?** Check the documentation or GitHub issues!

**Ready to deploy?** Follow the checklist above and you'll be live in 15 minutes! ⚡
