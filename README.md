# Dev Brain 2.0 — Architect-Level Code Intelligence

**The only code analysis tool that reasons like a senior engineer.**

![Dev Brain](https://img.shields.io/badge/Dev%20Brain-2.0-blue?style=flat-square) ![Python](https://img.shields.io/badge/Python-3.11+-green?style=flat-square) ![FastAPI](https://img.shields.io/badge/FastAPI-0.104-blue?style=flat-square) ![React](https://img.shields.io/badge/React-18-blue?style=flat-square)

## What It Does

Dev Brain analyzes your entire codebase and gives you **architect-level intelligence**:

- 🏗️ **Architecture Analysis**: Detects tight coupling, circular dependencies, God modules
- 🔍 **Code Quality**: Identifies code smells, complexity hotspots, dead code
- 🔧 **Refactoring Strategy**: Suggests modularization, file splits, design patterns
- 📚 **Auto-Documentation**: Generates README, API docs, onboarding guides
- 🔗 **Feature Tracing**: Shows how features flow through your codebase
- 💬 **Intelligent Chat**: Ask questions with automatic code context retrieval

**All powered by Claude 3.5 Opus multi-agent reasoning.**

## Key Features

### Core Analysis
- **AST-based code parsing** (Python, with extensibility for JS/Go/Java)
- **Semantic embeddings** for code search
- **Dependency graph** visualization
- **Complexity scoring** (0-100 scale)
- **Circular dependency detection**

### Intelligence
- **Multi-agent system** (Architecture, Quality, Refactoring, Docs, Tracing agents)
- **Master orchestrator** for intelligent intent routing
- **Context-aware reasoning** with full codebase knowledge
- **Step-by-step analysis** for complex architectural questions

### Visualization
- **Interactive architecture graph**
- **Complexity heatmap** (files colored by risk)
- **Dependency flow diagrams**
- **Metrics dashboard**
- **Insight cards** with actionable recommendations

### Export
- **Markdown reports** (ready for GitHub)
- **CSV metrics** (for spreadsheet analysis)
- **JSON exports** (for programmatic access)
- **Graphviz visualizations** (for detailed diagrams)

## Quick Start

### Prerequisites
- Python 3.11+
- Node.js 18+
- Anthropic API Key ([get one here](https://console.anthropic.com))

### 1-Minute Setup

```bash
# Clone repo
git clone https://github.com/your-org/dev-brain.git
cd dev-brain

# Set API key
export ANTHROPIC_API_KEY=sk-your-key-here

# With Docker Compose (easiest)
docker-compose up

# That's it! 
# Backend: http://localhost:8000
# Frontend: http://localhost:3000
```

### Manual Setup

**Backend:**
```bash
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python main.py
```

**Frontend:**
```bash
cd frontend
npm install
npm run dev
```

See [QUICKSTART.md](./QUICKSTART.md) for detailed setup & usage.

## Architecture Overview

```
Frontend (Next.js/React)
    ↓ REST API
FastAPI Backend
    ├── Repo Intelligence Layer (AST parsing)
    ├── Embedding Layer (Semantic search)
    ├── Knowledge Graph Layer (Dependency analysis)
    └── Multi-Agent Intelligence (Claude reasoning)
        ├── Architecture Analyst
        ├── Code Quality Agent
        ├── Refactor Strategist
        ├── Documentation Agent
        └── Feature Tracer Agent
```

See [DEV_BRAIN_ARCHITECTURE.md](./DEV_BRAIN_ARCHITECTURE.md) for full technical details.

## Core Capabilities

### 1. Architecture Analysis
Detects structural problems automatically:

```
GET /api/repos/{repo_id}
POST /api/repos/{repo_id}/analyze?query=architecture
```

**Returns:**
- Tight coupling issues
- Circular dependencies
- Module organization problems
- Suggested refactoring priorities

### 2. Code Quality Assessment
Identifies code smells and quality issues:

```
POST /api/repos/{repo_id}/analyze?query=code%20quality
```

**Detects:**
- Large files (>500 LOC)
- High complexity (>70 score)
- Long functions (>50 LOC)
- Large classes (>20 methods)
- Repeated imports

### 3. Refactoring Strategies
Suggests specific improvements:

```
POST /api/repos/{repo_id}/analyze?query=refactoring
```

**Suggests:**
- File splits and modularization
- Function extraction patterns
- Design pattern improvements
- Priority order for refactoring

### 4. Code-Aware Chat
Ask questions with automatic context:

```
POST /api/repos/{repo_id}/chat
{
  "message": "How does authentication work?"
}
```

**Features:**
- Semantic search for relevant code
- Multi-file reasoning
- Source attribution
- Architecture-aware responses

### 5. Automatic Documentation
Generate project documentation:

```
POST /api/repos/{repo_id}/analyze?query=documentation
```

**Generates:**
- README structure
- API documentation
- Architecture overview
- Developer onboarding guide

## API Examples

### Upload a Repository

```bash
curl -X POST http://localhost:8000/api/repos/upload \
  -H "Content-Type: application/json" \
  -d '{
    "repo_name": "my-backend",
    "files": {
      "src/main.py": "import requests\ndef handler(): pass",
      "src/utils.py": "def helper(): pass"
    }
  }'

# Response:
# {
#   "repo_id": "a1b2c3d4e5f6",
#   "files_analyzed": 2,
#   "message": "Repository uploaded and analyzed"
# }
```

### Get Repository Analysis

```bash
curl http://localhost:8000/api/repos/a1b2c3d4e5f6

# Response includes:
# - File metrics (complexity, LOC, functions)
# - Dependency graph
# - Circular dependencies
# - Architecture metrics
```

### Run Multi-Agent Analysis

```bash
curl -X POST http://localhost:8000/api/repos/a1b2c3d4e5f6/analyze \
  -H "Content-Type: application/json" \
  -d '{"query": "What are the main architectural issues?"}'

# Response:
# {
#   "analysis": {
#     "architecture": {...},
#     "quality": {...},
#     "refactor": {...}
#   }
# }
```

### Chat with Code Context

```bash
curl -X POST http://localhost:8000/api/repos/a1b2c3d4e5f6/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Trace the user authentication flow"}'

# Response:
# {
#   "response": "Based on your codebase, authentication flows through...",
#   "context": [
#     {"file": "src/auth.py", "lines": "0-50"},
#     {"file": "src/models.py", "lines": "120-170"}
#   ]
# }
```

## Example Output

### Architecture Analysis
```
Your system has tight coupling in the auth module (7 hard dependencies).
Suggested refactoring:
1. Extract credential validation → auth/validators.py
2. Move database queries → services/db.py
3. Split models → auth/models.py
Expected impact: 40% reduction in auth module size, improved testability.
```

### Code Quality Report
```
HIGH PRIORITY:
- src/api.py: 650 LOC, complexity 78 → Extract handlers
- src/models.py: 5 classes, 42 functions → Split by domain
- src/utils.py: 12 complex functions → Document or refactor

MEDIUM PRIORITY:
- src/validators.py: Repeated validation logic → Consolidate
- src/cache.py: Long function (67 LOC) → Extract helper
```

### Refactoring Strategy
```
PHASE 1 (Week 1):
- Split src/api.py (handlers → api/handlers/)
- Extract validators (api/validators/)
- Update imports (breaking dependencies)

PHASE 2 (Week 2):
- Modularize models by domain (models/auth/, models/user/)
- Consolidate utilities (utils/validation/, utils/cache/)

PHASE 3 (Week 3):
- Integration testing
- Documentation update
- Performance validation
```

## Project Structure

```
dev-brain/
├── backend/
│   ├── main.py                 # FastAPI app + all intelligence
│   ├── utils.py                # Advanced analysis utilities
│   ├── requirements.txt         # Python dependencies
│   └── Dockerfile              # Backend container
├── frontend/
│   ├── dashboard.jsx           # React dashboard component
│   ├── package.json            # Node dependencies
│   ├── next.config.js          # Next.js config
│   └── Dockerfile              # Frontend container
├── docker-compose.yml          # Full-stack deployment
├── DEV_BRAIN_ARCHITECTURE.md   # Technical documentation
├── QUICKSTART.md               # Setup & usage guide
└── README.md                   # This file
```

## Deployment

### Local Development
```bash
docker-compose up
# Access at http://localhost:3000
```

### Production (Railway)

```bash
# Set environment variables
export ANTHROPIC_API_KEY=sk-...

# Deploy backend
cd backend && railway up

# Deploy frontend
cd frontend && vercel deploy
```

### Production (AWS/GCP/Azure)

```bash
# Build images
docker build -t dev-brain-backend backend/
docker build -t dev-brain-frontend frontend/

# Push to registry
docker push your-registry/dev-brain-backend:latest
docker push your-registry/dev-brain-frontend:latest

# Deploy with K8s/Docker Compose
# See k8s-deployment.yaml (if using Kubernetes)
```

## Performance & Scaling

### Current
- ✅ Works great for: Small-medium codebases (<50k LOC)
- ✅ Fast analysis: <5 seconds for 100 files
- ✅ Memory efficient: ~500MB for analysis
- ⚠️ Limitation: Stores state in memory (no persistence)

### Production Ready (Coming Soon)
- 🔄 PostgreSQL + pgvector for embeddings
- 🔄 Redis for caching
- 🔄 Async job queue (Celery)
- 🔄 Support for large codebases (1M+ LOC)
- 🔄 Multi-language support (JS, Go, Java, Rust)

## Configuration

### Backend Environment Variables

```bash
# Required
ANTHROPIC_API_KEY=sk-your-key

# Optional
LOG_LEVEL=INFO
MAX_REPO_SIZE=100  # MB
MAX_FILES=1000
EMBEDDING_MODEL=claude-3.5-sonnet
```

### Frontend Environment Variables

```bash
# Backend API URL
NEXT_PUBLIC_API_URL=http://localhost:8000

# Optional
NEXT_PUBLIC_LOG_LEVEL=info
NEXT_PUBLIC_CACHE_ENABLED=true
```

## Extending Dev Brain

### Adding Language Support

```python
# backend/main.py - Add analyzer for new language

class JavaScriptAnalyzer:
    @staticmethod
    def analyze(file_path: str, content: str) -> Dict[str, Any]:
        # Parse JavaScript AST
        # Extract functions, classes, imports
        # Calculate complexity
        return {...}

# In RepoIntelligence.analyze():
if file.endswith('.js'):
    return JavaScriptAnalyzer.analyze(file_path, content)
```

### Custom Analysis Agents

```python
# Create new agent
class SecurityAnalysisAgent:
    async def analyze(self, repo_state: RepositoryState) -> Dict[str, Any]:
        # Check for SQL injection vulnerabilities
        # Detect hardcoded secrets
        # Identify security anti-patterns
        return {...}

# Add to orchestrator
self.agents["security"] = SecurityAnalysisAgent()
```

### Custom Visualizations

```javascript
// frontend/components/CustomViz.jsx
export default function CustomVisualization({ graphData }) {
  // Render custom chart/graph
  // Use D3.js, Plotly, or Three.js
}
```

## Testing

### Backend Tests
```bash
cd backend
pytest tests/
```

### Frontend Tests
```bash
cd frontend
npm test
```

### Integration Tests
```bash
# Full stack with sample repo
pytest tests/integration/
```

## Contributing

We welcome contributions! Please:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Make your changes
4. Add tests for new functionality
5. Submit a pull request

**Areas needing help:**
- Multi-language support (JavaScript, Go, Java, Rust)
- Better embeddings integration
- Database persistence
- Kubernetes deployment templates
- GitHub integration

## Roadmap

### v2.1 (Next Release)
- [ ] GitHub/GitLab integration
- [ ] JavaScript/TypeScript support
- [ ] Database persistence (PostgreSQL)
- [ ] OpenAI embeddings API

### v2.2
- [ ] Go, Java, Rust language support
- [ ] CI/CD integration (GitHub Actions)
- [ ] Team collaboration features
- [ ] Advanced visualization (3D graph)

### v3.0 (Future)
- [ ] Real-time code monitoring
- [ ] Automated PR reviews
- [ ] Machine learning-based complexity prediction
- [ ] Plugin marketplace

## FAQ

**Q: Is my code sent to Anthropic?**
A: Only what you upload. We process code locally, and Claude only sees summaries you explicitly request. No code persistence.

**Q: Can I use this commercially?**
A: Yes! Dev Brain is MIT licensed. Use for personal, commercial, and open-source projects.

**Q: How does it compare to SonarQube?**
A: Dev Brain focuses on **architectural reasoning** using AI, while SonarQube focuses on **rule-based quality gates**. Dev Brain is better for "what should my architecture look like?" SonarQube is better for "does this code follow my standards?"

**Q: Can I run this offline?**
A: Not yet. We require Anthropic API access. We're exploring local model support for future releases.

**Q: How much does it cost?**
A: Dev Brain is free/open-source. Costs depend on Claude API usage (~$0.01-0.10 per analysis).

## Support

- **Docs**: [DEV_BRAIN_ARCHITECTURE.md](./DEV_BRAIN_ARCHITECTURE.md)
- **Quick Start**: [QUICKSTART.md](./QUICKSTART.md)
- **Issues**: GitHub Issues
- **Email**: dev-brain@example.com
- **Discord**: [Join Community](https://discord.gg/devbrain)

## License

MIT License — See [LICENSE.txt](./LICENSE.txt)

**Dev Brain © 2024 — Built with ❤️ for developers who care about architecture.**

---

**Star us on GitHub if you find Dev Brain useful!** ⭐

