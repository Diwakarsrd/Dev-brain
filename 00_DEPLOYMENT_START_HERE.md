# 🚀 Dev Brain 2.0 — DEPLOYMENT START HERE

## ⚡ SUPER QUICK (Just 3 Commands)

```bash
# 1. Clone & setup
git clone https://github.com/YOUR_USERNAME/dev-brain.git
cd dev-brain

# 2. Push to GitHub (after creating repo)
git add . && git commit -m "Initial" && git push origin main

# 3. Deploy to Vercel
vercel --prod
```

**DONE!** Frontend is live. Backend: Use Railway (see below).

---

## 📋 Complete Deployment (20 minutes)

### Timeline
- **5 min**: Create GitHub repo + Push code
- **5 min**: Deploy frontend to Vercel
- **5 min**: Deploy backend to Railway
- **5 min**: Connect them together

---

## STEP-BY-STEP

### 1️⃣ CREATE GITHUB REPO (2 min)

**Go to:** [github.com/new](https://github.com/new)

**Fill in:**
- Repository name: `dev-brain`
- Description: "Architect-level code intelligence"
- Public / MIT License / Python .gitignore

**Copy the URL** (something like: `https://github.com/your-username/dev-brain.git`)

---

### 2️⃣ PUSH TO GITHUB (3 min)

```bash
# Download this entire folder to your computer

# In terminal, navigate to the folder:
cd dev-brain

# Initialize git
git init
git config user.name "Your Name"
git config user.email "your@email.com"

# Commit everything
git add .
git commit -m "Initial commit: Dev Brain 2.0"

# Add remote (replace with your URL from Step 1)
git remote add origin https://github.com/YOUR_USERNAME/dev-brain.git

# Push
git branch -M main
git push -u origin main
```

**✓ Your code is on GitHub!**

---

### 3️⃣ DEPLOY FRONTEND TO VERCEL (5 min)

**Go to:** [vercel.com](https://vercel.com)

1. **Sign Up** → Continue with GitHub
2. **Import Project** → Find dev-brain repo
3. **Configure:**
   - Framework: `Next.js`
   - Root Directory: `./frontend`
   - Build: `npm run build`
4. **Click Deploy**

**Wait 2-3 minutes...**

**✓ Your frontend is live!** (URL shown in Vercel)

Example: `https://dev-brain.vercel.app`

---

### 4️⃣ DEPLOY BACKEND TO RAILWAY (5 min)

**Go to:** [railway.app](https://railway.app)

1. **Sign Up** → Continue with GitHub
2. **New Project** → Deploy from GitHub repo
3. **Select** dev-brain repository
4. **Configure Environment Variables:**
   - Click **Add Variable**
   - Name: `ANTHROPIC_API_KEY`
   - Value: Get from [console.anthropic.com/api/keys](https://console.anthropic.com/api/keys)
   - Add: `PYTHONUNBUFFERED=1`
5. **Click Deploy**

**Wait 3-5 minutes...**

**✓ Your backend is live!** Copy the URL shown

Example: `https://dev-brain-api-production.up.railway.app`

---

### 5️⃣ CONNECT THEM (1 min)

**Go back to:** Vercel Dashboard

1. **Settings** → **Environment Variables**
2. **Add Variable:**
   - Name: `NEXT_PUBLIC_API_URL`
   - Value: Your Railway URL from Step 4
   - Example: `https://dev-brain-api-production.up.railway.app`
3. **Click Save** → Vercel auto-redeploys

**Done!** 🎉

---

## ✅ VERIFY IT WORKS

### Test Frontend
- Open: `https://dev-brain.vercel.app`
- Should see landing page + dashboard
- Try clicking around

### Test Backend
```bash
curl https://YOUR-RAILWAY-URL/api/health
# Should show: {"status":"ok","repos":0}
```

### Test Connection
- Open Vercel URL
- Go to **Dashboard** tab
- Try typing in chat
- Should not see CORS errors (F12 console)

---

## 🎯 WHAT YOU NOW HAVE

| Component | Location | Live |
|-----------|----------|------|
| **Code** | GitHub | https://github.com/YOUR_USERNAME/dev-brain |
| **Frontend** | Vercel | https://dev-brain.vercel.app |
| **Backend** | Railway | https://dev-brain-api-*.railway.app |

---

## 🔑 IMPORTANT: GET YOUR ANTHROPIC API KEY

**You NEED this for the backend to work!**

1. Go to: [console.anthropic.com/api/keys](https://console.anthropic.com/api/keys)
2. **Create New Key**
3. Copy the key (looks like: `sk-ant-v1-...`)
4. **Paste it in Railway** (Environment Variables)
5. **Redeploy Railway**

---

## ❓ COMMON ISSUES

### "Frontend not connecting to backend"
- ✓ Did you set `NEXT_PUBLIC_API_URL` in Vercel?
- ✓ Did you redeploy Vercel after setting it?
- ✓ Is your Railway URL correct?

### "Backend returning 404 or 500"
- ✓ Did you add `ANTHROPIC_API_KEY`?
- ✓ Did you redeploy Railway after adding it?
- ✓ Check Railway logs

### "Build failed on Vercel"
- ✓ Run locally: `cd frontend && npm run build`
- ✓ Check for errors
- ✓ View Vercel build logs

### "Railway build failed"
- ✓ Check Railway logs
- ✓ Ensure `ANTHROPIC_API_KEY` is set
- ✓ Ensure Python dependencies installed

---

## 📚 FULL DOCUMENTATION

| Guide | What It Covers |
|-------|----------------|
| **DEPLOYMENT_CHECKLIST.md** | Quick checklist + troubleshooting |
| **GITHUB_VERCEL_DEPLOYMENT.md** | Detailed step-by-step (50 pages) |
| **deploy.sh** | Automated deployment script |
| **README.md** | Project overview |
| **QUICKSTART.md** | Local development guide |

---

## 💬 QUICK COMMANDS

```bash
# Update code after deployment
git add .
git commit -m "Your change"
git push origin main
# Auto-deploys to Vercel + Railway!

# View logs
vercel logs dev-brain --tail      # Vercel
railway logs --tail               # Railway

# Rollback
# Vercel: Click "Deployments" → Select old → "Promote to Production"
# Railway: Click "Deployments" → Select old → "Revert"
```

---

## 🎁 BONUS: CUSTOM DOMAIN (Optional)

Want `myapp.com` instead of vercel.app?

1. **Buy domain** at Namecheap/GoDaddy
2. **In Vercel:** Settings → Domains → Add domain
3. **Follow Vercel's DNS instructions**
4. **Wait 24-48 hours**

---

## 🏁 FINAL CHECKLIST

Before you claim victory:

- [ ] GitHub repo created and code pushed
- [ ] Vercel project created and frontend deployed
- [ ] Railway project created and backend deployed
- [ ] ANTHROPIC_API_KEY added to Railway
- [ ] NEXT_PUBLIC_API_URL added to Vercel
- [ ] Frontend loads without errors
- [ ] Backend health check works
- [ ] Chat interface responsive
- [ ] No CORS errors in console

---

## 🎉 YOU'RE LIVE!

Congratulations! Your Dev Brain 2.0 is now live worldwide. 🌍

**Next steps:**
1. Share the URL with your team
2. Gather feedback
3. Push updates to GitHub
4. Auto-deploys happen instantly

---

## 📞 NEED HELP?

**Exact error in console?** → Check GITHUB_VERCEL_DEPLOYMENT.md troubleshooting
**Deployment stuck?** → Check DEPLOYMENT_CHECKLIST.md
**Code changes?** → Git push → Auto-redeploy happens in 2-3 min
**Want custom domain?** → GITHUB_VERCEL_DEPLOYMENT.md Part 9

---

## 🚀 QUICK REFERENCE URLS

- **Create GitHub Repo**: https://github.com/new
- **Vercel Dashboard**: https://vercel.com/dashboard
- **Railway Dashboard**: https://railway.app/dashboard
- **Anthropic API Keys**: https://console.anthropic.com/api/keys
- **This Project GitHub**: https://github.com/YOUR_USERNAME/dev-brain

---

**Questions?** Read the relevant guide above.

**Ready?** Follow the 5 steps and you'll be live in 20 minutes! ⚡

**You got this!** 🔥
