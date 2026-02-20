# Dev Brain 2.0 — Architecture Documentation

## System Overview

Dev Brain is an enterprise-grade code intelligence platform that analyzes any repository and provides architect-level insights using multi-agent reasoning, semantic search, and knowledge graph analysis.

```
┌─────────────────────────────────────────────────────────────┐
│                     Frontend (Next.js/React)                 │
│  Interactive Dashboard, Chat, Architecture Visualization     │
└──────────────────────┬──────────────────────────────────────┘
                       │ REST API
                       ▼
┌─────────────────────────────────────────────────────────────┐
│                   FastAPI Backend                            │
├─────────────────────────────────────────────────────────────┤
│                                                               │
│  ┌──────────────────┐  ┌──────────────────┐                  │
│  │ Repo Intelligence│  │ Embedding Store  │                  │
│  │ Layer (AST)      │  │ (Semantic Search)│                  │
│  └──────────────────┘  └──────────────────┘                  │
│           │                     │                             │
│           └──────────┬──────────┘                             │
│                      ▼                                        │
│           ┌──────────────────────┐                            │
│           │ Knowledge Graph      │                            │
│           │ (Architecture Map)   │                            │
│           └──────────────────────┘                            │
│                      │                                        │
│                      ▼                                        │
│    ┌────────────────────────────────────┐                    │
│    │   Master Orchestrator (Router)     │                    │
│    └────────────────────────────────────┘                    │
│        │      │       │      │      │                        │
│        ▼      ▼       ▼      ▼      ▼                        │
│    ┌──────┐ ┌──────┐ ┌────────────┐ ┌────────┐ ┌────────┐  │
│    │Arch  │ │Code  │ │Refactor    │ │Docs    │ │Feature │  │
│    │Agent │ │Qual. │ │Strategist  │ │Agent   │ │Tracer  │  │
│    │      │ │Agent │ │            │ │        │ │Agent   │  │
│    └──────┘ └──────┘ └────────────┘ └────────┘ └────────┘  │
│         (Uses Claude Opus 4.5 for reasoning)                 │
│                                                               │
└─────────────────────────────────────────────────────────────┘
```

## Core Components

### 1. Repo Intelligence Layer (Stage 1)

**File:** `backend/main.py` - `RepoIntelligence` class

Extracts structural information using AST parsing:

- **Python AST Walking**: Parses functions, classes, imports, complexity
- **Cyclomatic Complexity**: Measures code control flow complexity
- **Code Smell Detection**: Identifies long functions, large classes, high nesting
- **Import Analysis**: Tracks module dependencies

```python
metadata = RepoIntelligence.analyze_python_file(path, content)
# Returns:
{
  "functions": [{"name": "foo", "args": [...], "complexity": 2}],
  "classes": [{"name": "Bar", "methods": [...]}],
  "imports": ["requests", "numpy"],
  "complexity_score": 45,
  "lines": 234
}
```

### 2. Embedding Layer (Stage 2)

**File:** `backend/main.py` - `EmbeddingStore` class

Creates semantic embeddings for code retrieval:

- **File Chunking**: Splits files into 50-line semantic chunks
- **Chunk Embedding**: Creates vector representations of code
- **Semantic Search**: Retrieves relevant code for any query
- **Hierarchical Retrieval**: Function-level, file-level, module-level

```python
store.embed_file(path, content)
# Chunks file and creates embeddings

relevant_chunks = store.semantic_search("authentication flow", top_k=5)
# Returns most similar code chunks
```

**Note**: In production, use OpenAI embeddings API or local model for better quality.

### 3. Knowledge Graph Layer (Stage 3)

**File:** `backend/main.py` - `KnowledgeGraph` class

Builds directed graph of dependencies and architecture:

- **Nodes**: Files, modules, classes
- **Edges**: Import relationships, function calls
- **Circular Dependency Detection**: Finds cycles using networkx
- **Architecture Metrics**: Connectivity, complexity distribution
- **JSON Export**: For frontend visualization

```python
graph = KnowledgeGraph()
graph.add_file(path, metadata)
graph.add_import(from_file, to_file, module_name)
graph.detect_circular_dependencies()
# Returns: [[file_a, file_b, file_a], ...]

arch = graph.get_architecture_summary()
# Returns:
{
  "num_files": 156,
  "num_edges": 342,
  "circular_dependencies": 3,
  "avg_complexity": 34.5,
  "max_complexity": 89
}
```

### 4. Multi-Agent Intelligence (Stage 4)

**File:** `backend/main.py` - Agent classes

**Master Orchestrator**: Routes queries to specialized agents based on intent classification.

#### Agent Types:

**A. Architecture Analyst Agent**
- Analyzes system structure and coupling
- Identifies architectural issues
- Suggests modular organization
- Uses repo metrics to guide analysis

```python
analysis = await ArchitectureAnalyst().analyze(repo_state)
# "Your codebase has tight coupling in auth module (7 hard deps).
#  Suggest splitting into separate submodules..."
```

**B. Code Quality Agent**
- Detects code smells per file
- Ranks issues by severity
- Suggests specific fixes
- Provides remediation steps

```python
quality = await CodeQualityAgent().analyze(repo_state)
# {
#   "smells": {
#     "src/auth.py": ["large_file", "high_complexity"],
#     "src/api.py": ["long_functions"]
#   },
#   "recommendations": "..."
# }
```

**C. Refactor Strategist Agent**
- Proposes modularization strategies
- Suggests function extractions
- Recommends design patterns
- Creates refactoring roadmap

```python
strategy = await RefactorStrategist().analyze(repo_state)
# "Split src/auth.py (520 LOC) into:
#  - auth/handlers.py
#  - auth/validators.py
#  - auth/models.py"
```

**D. Documentation Agent**
- Generates README structure
- Creates API documentation
- Writes architecture summaries
- Produces onboarding guide

```python
docs = await DocumentationAgent().analyze(repo_state)
# Outputs: README, API docs, architecture diagram descriptions
```

**E. Feature Tracer Agent**
- Traces feature flow across files
- Shows call chains
- Maps data flow
- Lists dependencies touched

```python
trace = await FeatureTracerAgent().analyze("authentication flow", repo_state)
# "Authentication flow:
#  1. login.py::handle_login()
#  2. auth/validators.py::validate_credentials()
#  3. services/db.py::query_user()
#  ..."
```

## API Endpoints

### 1. Upload Repository

**POST** `/api/repos/upload`

Upload code files for analysis.

```bash
curl -X POST http://localhost:8000/api/repos/upload \
  -H "Content-Type: application/json" \
  -d '{
    "repo_name": "my-project",
    "files": {
      "src/main.py": "import requests\ndef foo(): pass",
      "src/utils.py": "def bar(): pass"
    }
  }'
```

**Response:**
```json
{
  "repo_id": "a1b2c3d4e5f6",
  "files_analyzed": 2,
  "message": "Repository uploaded and analyzed"
}
```

### 2. Get Repository Analysis

**GET** `/api/repos/{repo_id}`

Retrieve full repository analysis including metrics and graph.

```bash
curl http://localhost:8000/api/repos/a1b2c3d4e5f6
```

**Response:**
```json
{
  "repo_id": "a1b2c3d4e5f6",
  "repo_name": "my-project",
  "files": [
    {
      "path": "src/main.py",
      "language": "python",
      "lines": 145,
      "complexity_score": 32,
      "functions": [...],
      "classes": [...],
      "imports": [...]
    }
  ],
  "metrics": {
    "total_files": 2,
    "total_lines": 289,
    "avg_complexity": 34.5,
    "circular_dependencies": [],
    "graph": {
      "nodes": [...],
      "edges": [...]
    }
  }
}
```

### 3. Run Multi-Agent Analysis

**POST** `/api/repos/{repo_id}/analyze`

Trigger specialized agent analysis on query.

```bash
curl -X POST http://localhost:8000/api/repos/a1b2c3d4e5f6/analyze \
  -H "Content-Type: application/json" \
  -d '{
    "query": "What are the main architectural issues?"
  }'
```

**Response:**
```json
{
  "query": "What are the main architectural issues?",
  "analysis": {
    "architecture": {
      "assessment": "Your system has tight coupling...",
      "metrics": {...}
    },
    "quality": {
      "smells": {...},
      "recommendations": "..."
    },
    "refactor": {
      "strategy": "...",
      "priority_files": [...]
    }
  }
}
```

### 4. Chat with Code Context

**POST** `/api/repos/{repo_id}/chat`

Ask questions about the codebase with automatic semantic context retrieval.

```bash
curl -X POST http://localhost:8000/api/repos/a1b2c3d4e5f6/chat \
  -H "Content-Type: application/json" \
  -d '{
    "message": "How does authentication work?"
  }'
```

**Response:**
```json
{
  "message": "How does authentication work?",
  "response": "Based on your codebase...",
  "context": [
    {
      "file": "src/auth.py",
      "lines": "0-50"
    },
    {
      "file": "src/models.py",
      "lines": "120-170"
    }
  ]
}
```

## Frontend Architecture

**File:** `frontend/dashboard.jsx`

Built with React + Tailwind CSS, featuring:

### Layout
- **Left Sidebar**: Repository selector, file tree, metrics
- **Center**: Insight cards, architecture graph, analysis results
- **Right Sidebar**: Architecture assistant chat

### Key Features

1. **Real-Time Chat Interface**
   - Code-aware conversational AI
   - Shows relevant code context
   - Semantic search integration

2. **Insight Cards**
   - Circular dependencies
   - Refactoring priorities
   - Dead code detection
   - Test coverage

3. **Architecture Graph Visualization**
   - Interactive node graph
   - Dependency visualization
   - Complexity heatmap

4. **Metrics Dashboard**
   - File complexity scoring
   - Code smell detection
   - Circular dependency tracking
   - Coverage metrics

## Deployment

### Backend Deployment (Railway)

```bash
# Build Docker image
docker build -t dev-brain-backend backend/

# Push to Railway
railway up

# Environment variables
ANTHROPIC_API_KEY=sk-...
```

### Frontend Deployment (Vercel)

```bash
# Deploy Next.js
vercel deploy

# Set environment variables
NEXT_PUBLIC_API_URL=https://api.devbrain.com
```

## Data Flow Example

### User uploads a Python repository:

1. **Upload Endpoint** receives repo files
2. **RepoIntelligence** parses each `.py` file
3. **EmbeddingStore** creates semantic chunks and embeddings
4. **KnowledgeGraph** builds import dependency graph
5. **Circular Dependency Detection** runs
6. **RepositoryState** is stored in memory
7. **Frontend** receives `repo_id` and displays metrics

### User asks a question:

1. **Frontend** sends query to `/api/repos/{repo_id}/chat`
2. **EmbeddingStore** performs semantic search
3. **Relevant code chunks** are retrieved
4. **Prompt** is constructed with context
5. **Claude Opus 4.5** generates response
6. **Frontend** displays response + source references

### User requests architecture analysis:

1. **Frontend** sends query to `/api/repos/{repo_id}/analyze`
2. **MasterOrchestrator** classifies intent
3. **Multiple agents** run in parallel/sequence
4. **ArchitectureAnalyst** summarizes structure
5. **CodeQualityAgent** detects smells
6. **RefactorStrategist** suggests improvements
7. **Results** aggregated and returned
8. **Frontend** displays insights dashboard

## Advanced Features Explained

### Circular Dependency Detection

Uses networkx to find cycles in import graph:

```python
cycles = list(nx.simple_cycles(graph))
# Returns: [[auth.py, services.py, utils.py, auth.py], ...]
```

**Why it matters**: Circular imports break modularity and make testing difficult.

### Code Smell Detection

Heuristic-based detection:
- Files > 500 LOC → "large_file"
- Complexity > 70 → "high_complexity"
- Functions > 50 LOC → "long_functions"
- Classes > 20 methods → "large_classes"

### Complexity Scoring

Combines multiple factors:
```
score = 
  (5 * num_if_statements) +
  (3 * num_loops) +
  (2 * max_nesting_depth) +
  (file_length / 100)
```

Normalized to 0-100 scale for display.

### Dead Code Detection

Heuristic approach:
1. Track all function definitions
2. Track all function calls in codebase
3. Flag functions never called
4. Flag files never imported

(Note: This is conservative; may have false positives with dynamic calls)

## Scaling Considerations

### Current Limitations
- Stores repo state in memory (not persistent)
- Simple embeddings (not using professional API)
- Limited to Python files (extensible to JS, Go, etc.)
- Single-process (no queuing)

### Production Improvements

1. **Persistent Storage**
   ```python
   # Use PostgreSQL with pgvector for embeddings
   from sqlalchemy import create_engine
   from pgvector.sqlalchemy import Vector
   ```

2. **Better Embeddings**
   ```python
   # Use OpenAI or local model
   response = client.embeddings.create(
       model="text-embedding-3-small",
       input=text
   )
   ```

3. **Async Processing**
   ```python
   # Use Celery for background jobs
   @celery.task
   def analyze_repo(repo_id):
       # Long-running analysis
   ```

4. **Caching**
   ```python
   # Cache embeddings and analysis results
   @cache.cached(timeout=3600)
   def get_repo_analysis(repo_id):
       # ...
   ```

5. **Multi-Language Support**
   ```python
   if file.endswith('.js'):
       analyzer = JavaScriptAnalyzer()
   elif file.endswith('.go'):
       analyzer = GoAnalyzer()
   ```

## Testing

### Backend Unit Tests

```python
# tests/test_repo_intelligence.py
def test_cyclomatic_complexity():
    code = """
    def foo(x):
        if x > 0:
            if x > 5:
                return 1
        return 0
    """
    result = RepoIntelligence.analyze_python_file("test.py", code)
    assert result["complexity_score"] > 0

def test_circular_dependency_detection():
    graph = KnowledgeGraph()
    graph.add_file("a.py", metadata)
    graph.add_file("b.py", metadata)
    graph.add_import("a.py", "b.py", "b")
    graph.add_import("b.py", "a.py", "a")
    cycles = graph.detect_circular_dependencies()
    assert len(cycles) == 1
```

### Frontend Component Tests

```javascript
// tests/InsightCard.test.jsx
describe('InsightCard', () => {
  it('renders with critical severity styling', () => {
    const { container } = render(
      <InsightCard severity="critical" />
    );
    expect(container.querySelector('.border-red-500')).toBeTruthy();
  });
});
```

## License

MIT - Use freely for commercial and personal projects.

## Support

- **Documentation**: See this file
- **Issues**: GitHub issues
- **Feedback**: dev-brain@example.com
