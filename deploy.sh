#!/bin/bash

# Dev Brain 2.0 — Automated Deployment Script
# Usage: ./deploy.sh <github-username> <vercel-token>

set -e

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Functions
print_success() {
    echo -e "${GREEN}✓ $1${NC}"
}

print_error() {
    echo -e "${RED}✗ $1${NC}"
}

print_info() {
    echo -e "${YELLOW}ℹ $1${NC}"
}

# Check prerequisites
check_prerequisites() {
    print_info "Checking prerequisites..."
    
    # Check git
    if ! command -v git &> /dev/null; then
        print_error "Git is not installed"
        exit 1
    fi
    print_success "Git found"
    
    # Check node
    if ! command -v node &> /dev/null; then
        print_error "Node.js is not installed"
        exit 1
    fi
    print_success "Node.js found"
    
    # Check npm
    if ! command -v npm &> /dev/null; then
        print_error "npm is not installed"
        exit 1
    fi
    print_success "npm found"
    
    print_info "All prerequisites met!"
}

# Configure git
configure_git() {
    print_info "Configuring Git..."
    
    read -p "Enter your GitHub username: " GITHUB_USERNAME
    read -p "Enter your email: " EMAIL
    
    git config --global user.name "$GITHUB_USERNAME"
    git config --global user.email "$EMAIL"
    
    print_success "Git configured"
}

# Initialize git repo
init_git_repo() {
    print_info "Initializing Git repository..."
    
    # Check if already a git repo
    if [ -d .git ]; then
        print_info "Already a git repository"
        return
    fi
    
    git init
    print_success "Git repository initialized"
}

# Create .gitignore
create_gitignore() {
    print_info "Creating .gitignore..."
    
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
EOF
    
    print_success ".gitignore created"
}

# Create initial commit
create_initial_commit() {
    print_info "Creating initial commit..."
    
    git add .
    
    git commit -m "Initial commit: Dev Brain 2.0

- Backend: FastAPI with multi-agent AI system
- Frontend: React/Next.js with premium UI/UX
- Tests: Comprehensive test suite
- Docs: Complete deployment guides" || true
    
    print_success "Initial commit created"
}

# Push to GitHub
push_to_github() {
    print_info "Pushing to GitHub..."
    
    read -p "Enter your repository name (default: dev-brain): " REPO_NAME
    REPO_NAME=${REPO_NAME:-dev-brain}
    
    read -p "Enter your GitHub personal access token: " GITHUB_TOKEN
    
    # Add remote
    git remote remove origin 2>/dev/null || true
    git remote add origin https://$GITHUB_TOKEN@github.com/$GITHUB_USERNAME/$REPO_NAME.git
    
    # Push
    git branch -M main
    git push -u origin main
    
    print_success "Pushed to GitHub"
    print_info "Repository: https://github.com/$GITHUB_USERNAME/$REPO_NAME"
}

# Install Vercel CLI
install_vercel_cli() {
    print_info "Installing Vercel CLI..."
    
    npm install -g vercel
    
    print_success "Vercel CLI installed"
}

# Deploy to Vercel
deploy_to_vercel() {
    print_info "Deploying to Vercel..."
    
    read -p "Enter your Vercel token: " VERCEL_TOKEN
    
    cd frontend
    
    # Login to Vercel
    vercel --token=$VERCEL_TOKEN --confirm
    
    cd ..
    
    print_success "Deployed to Vercel"
}

# Summary
print_summary() {
    cat << EOF

${GREEN}════════════════════════════════════════════${NC}
${GREEN}✓ Deployment Complete!${NC}
${GREEN}════════════════════════════════════════════${NC}

${YELLOW}Next Steps:${NC}

1. ${GREEN}GitHub${NC}
   Repository: https://github.com/$GITHUB_USERNAME/$REPO_NAME
   
2. ${GREEN}Vercel Frontend${NC}
   Dashboard: https://vercel.com/dashboard
   
3. ${GREEN}Backend (Railway)${NC}
   1. Go to https://railway.app
   2. Create new project
   3. Import your GitHub repo
   4. Add ANTHROPIC_API_KEY env var
   5. Deploy
   
4. ${GREEN}Final Steps${NC}
   1. Copy Railway API URL
   2. Set NEXT_PUBLIC_API_URL in Vercel env vars
   3. Redeploy Vercel frontend
   4. Test at your Vercel URL

${YELLOW}Documentation:${NC}
- GITHUB_VERCEL_DEPLOYMENT.md (complete guide)
- README.md (project overview)
- QUICKSTART.md (development guide)

${YELLOW}Support:${NC}
- Vercel: https://vercel.com/docs
- Railway: https://railway.app/docs
- GitHub: https://docs.github.com

${GREEN}You're live! 🚀${NC}

EOF
}

# Main execution
main() {
    print_info "Dev Brain 2.0 — Deployment Script"
    print_info "==================================\n"
    
    check_prerequisites
    
    read -p "Continue with deployment? (y/n) " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        print_error "Deployment cancelled"
        exit 1
    fi
    
    configure_git
    init_git_repo
    create_gitignore
    create_initial_commit
    push_to_github
    
    read -p "Deploy to Vercel now? (y/n) " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        install_vercel_cli
        deploy_to_vercel
    fi
    
    print_summary
}

# Run main
main "$@"
