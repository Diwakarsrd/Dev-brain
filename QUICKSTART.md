# Dev Brain 2.0 — Quick Start Guide

## Installation & Setup (5 minutes)

### Prerequisites
- Python 3.11+
- Node.js 18+
- Docker (optional, for containerization)
- Anthropic API Key

### Backend Setup

```bash
# Clone repo
git clone https://github.com/your-org/dev-brain.git
cd dev-brain

# Create Python virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
cd backend
pip install -r requirements.txt

# Set API key
export ANTHROPIC_API_KEY=sk-your-key-here

# Start backend
python main.py
# Server running at http://localhost:8000
```

### Frontend Setup

```bash
# In new terminal
cd frontend
npm install
npm run dev
# Frontend at http://localhost:3000
```

### With Docker

```bash
# Backend
cd backend
docker build -t dev-brain-backend .
docker run -p 8000:8000 -e ANTHROPIC_API_KEY=sk-... dev-brain-backend

# Frontend
cd frontend
docker build -t dev-brain-frontend .
docker run -p 3000:3000 dev-brain-frontend
```

## Core Usage

### 1. Upload Your First Repository

```python
import requests
import json

# Read your repository files
repo_files = {
    "src/main.py": open("src/main.py").read(),
    "src/utils.py": open("src/utils.py").read(),
    "tests/test_main.py": open("tests/test_main.py").read(),
}

# Upload
response = requests.post(
    "http://localhost:8000/api/repos/upload",
    json={
        "repo_name": "my-project",
        "files": repo_files
    }
)

result = response.json()
repo_id = result["repo_id"]
print(f"Uploaded! Repo ID: {repo_id}")
# Output: Uploaded! Repo ID: a1b2c3d4e5f6
```

### 2. Get Repository Analysis

```python
# Get comprehensive analysis
response = requests.get(f"http://localhost:8000/api/repos/{repo_id}")
analysis = response.json()

print(f"Files: {analysis['metrics']['total_files']}")
print(f"Lines: {analysis['metrics']['total_lines']}")
print(f"Avg Complexity: {analysis['metrics']['avg_complexity']}")
print(f"Circular Deps: {len(analysis['metrics']['circular_dependencies'])}")

# Access architecture graph
graph = analysis['graph']
print(f"Nodes: {len(graph['nodes'])}, Edges: {len(graph['edges'])}")
```

### 3. Run Multi-Agent Analysis

```python
# Ask about architecture
response = requests.post(
    f"http://localhost:8000/api/repos/{repo_id}/analyze",
    json={"query": "What are the main architectural issues?"}
)

analysis = response.json()
print(analysis["analysis"]["architecture"]["assessment"])

# Ask about code quality
response = requests.post(
    f"http://localhost:8000/api/repos/{repo_id}/analyze",
    json={"query": "What code smells did you detect?"}
)

quality = response.json()["analysis"]["quality"]
print(quality["recommendations"])

# Get refactoring strategy
response = requests.post(
    f"http://localhost:8000/api/repos/{repo_id}/analyze",
    json={"query": "How should I refactor this code?"}
)

refactor = response.json()["analysis"]["refactor"]
print(refactor["strategy"])
```

### 4. Chat with Code Context

```python
# Ask specific questions
messages = [
    "How does authentication work in this codebase?",
    "Which files have the highest complexity?",
    "What's the purpose of the utils module?",
]

for question in messages:
    response = requests.post(
        f"http://localhost:8000/api/repos/{repo_id}/chat",
        json={"message": question}
    )
    
    result = response.json()
    print(f"\nQ: {question}")
    print(f"A: {result['response']}")
    print(f"Sources: {result['context']}")
```

## Advanced Usage

### Analyzing Specific Metrics

```python
import json

response = requests.get(f"http://localhost:8000/api/repos/{repo_id}")
data = response.json()

# Find most complex files
complexity_ranking = sorted(
    data['files'],
    key=lambda f: f['complexity_score'],
    reverse=True
)

print("Most Complex Files:")
for i, file in enumerate(complexity_ranking[:5], 1):
    print(f"{i}. {file['path']}: {file['complexity_score']:.1f}")

# Find largest files
size_ranking = sorted(
    data['files'],
    key=lambda f: f['lines'],
    reverse=True
)

print("\nLargest Files:")
for i, file in enumerate(size_ranking[:5], 1):
    print(f"{i}. {file['path']}: {file['lines']} lines")

# Analyze import structure
print("\nImport Dependencies:")
for node in data['graph']['nodes'][:10]:
    print(f"- {node['label']}: {node.get('functions', 0)} functions")
```

### Batch Analysis of Multiple Repos

```python
repos_to_analyze = [
    ("project-a", files_a),
    ("project-b", files_b),
    ("project-c", files_c),
]

repo_ids = []

for repo_name, files in repos_to_analyze:
    response = requests.post(
        "http://localhost:8000/api/repos/upload",
        json={"repo_name": repo_name, "files": files}
    )
    repo_id = response.json()["repo_id"]
    repo_ids.append((repo_name, repo_id))
    print(f"Uploaded {repo_name}: {repo_id}")

# Analyze all
for repo_name, repo_id in repo_ids:
    response = requests.get(f"http://localhost:8000/api/repos/{repo_id}")
    metrics = response.json()["metrics"]
    print(f"\n{repo_name}:")
    print(f"  Files: {metrics['total_files']}")
    print(f"  Avg Complexity: {metrics['avg_complexity']:.1f}")
    print(f"  Circular Deps: {len(metrics['circular_dependencies'])}")
```

### Custom Analysis Script

```python
#!/usr/bin/env python3
"""
Example: Analyze a GitHub repository and generate a report
"""

import requests
import pathlib
import sys
from datetime import datetime

def load_repo_files(repo_path):
    """Load all Python files from a directory."""
    files = {}
    for py_file in pathlib.Path(repo_path).rglob("*.py"):
        if "venv" not in py_file.parts and "__pycache__" not in py_file.parts:
            rel_path = py_file.relative_to(repo_path)
            files[str(rel_path)] = py_file.read_text()
    return files

def generate_report(repo_id, repo_name):
    """Generate comprehensive analysis report."""
    
    # Get repository data
    response = requests.get(f"http://localhost:8000/api/repos/{repo_id}")
    data = response.json()
    
    # Run full analysis
    response = requests.post(
        f"http://localhost:8000/api/repos/{repo_id}/analyze",
        json={"query": "Provide a complete architecture and quality assessment"}
    )
    analysis = response.json()["analysis"]
    
    # Generate report
    report = f"""
# {repo_name} - Code Analysis Report
Generated: {datetime.now().isoformat()}

## Executive Summary
Total Files: {data['metrics']['total_files']}
Total Lines: {data['metrics']['total_lines']}
Average Complexity: {data['metrics']['avg_complexity']:.1f}/100
Circular Dependencies: {len(data['metrics']['circular_dependencies'])}

## Architecture Assessment
{analysis.get('architecture', {}).get('assessment', 'N/A')}

## Code Quality Findings
{analysis.get('quality', {}).get('recommendations', 'N/A')}

## Refactoring Recommendations
{analysis.get('refactor', {}).get('strategy', 'N/A')}

## Documentation Generated
{analysis.get('documentation', {}).get('documentation', 'N/A')}

## File-Level Metrics

### Most Complex Files
"""
    
    complexity_files = sorted(data['files'], key=lambda f: f['complexity_score'], reverse=True)
    for file in complexity_files[:10]:
        report += f"- {file['path']}: {file['complexity_score']:.1f} ({file['lines']} LOC)\n"
    
    report += "\n### Largest Files\n"
    size_files = sorted(data['files'], key=lambda f: f['lines'], reverse=True)
    for file in size_files[:10]:
        report += f"- {file['path']}: {file['lines']} lines\n"
    
    return report

# Main
if __name__ == "__main__":
    repo_path = sys.argv[1] if len(sys.argv) > 1 else "."
    repo_name = pathlib.Path(repo_path).name
    
    print(f"Loading {repo_name}...")
    files = load_repo_files(repo_path)
    print(f"Found {len(files)} Python files")
    
    print("Uploading...")
    response = requests.post(
        "http://localhost:8000/api/repos/upload",
        json={"repo_name": repo_name, "files": files}
    )
    repo_id = response.json()["repo_id"]
    print(f"Uploaded: {repo_id}")
    
    print("Analyzing...")
    report = generate_report(repo_id, repo_name)
    
    # Save report
    output_file = f"{repo_name}_analysis_report.md"
    with open(output_file, "w") as f:
        f.write(report)
    
    print(f"Report saved to {output_file}")
    print("\n" + report)
```

**Usage:**
```bash
python analyze_repo.py /path/to/your/repo
# Generates: my-repo_analysis_report.md
```

## API Response Examples

### Repository Upload
```json
{
  "repo_id": "a1b2c3d4e5f6",
  "files_analyzed": 24,
  "message": "Repository uploaded and analyzed"
}
```

### Repository Data
```json
{
  "repo_id": "a1b2c3d4e5f6",
  "repo_name": "my-project",
  "files": [
    {
      "path": "src/main.py",
      "language": "python",
      "lines": 245,
      "complexity_score": 52,
      "functions": [
        {
          "name": "process_request",
          "line": 15,
          "args": ["request", "context"],
          "body_length": 42,
          "cyclomatic_complexity": 6
        }
      ],
      "classes": [
        {
          "name": "RequestHandler",
          "line": 100,
          "methods": ["__init__", "handle", "validate"],
          "size": 45
        }
      ],
      "imports": ["requests", "json", "typing"]
    }
  ],
  "metrics": {
    "total_files": 24,
    "total_lines": 8432,
    "avg_complexity": 34.5,
    "circular_dependencies": [],
    "graph": {
      "nodes": [...],
      "edges": [...]
    }
  }
}
```

### Chat Response
```json
{
  "message": "How does authentication work?",
  "response": "Based on your codebase, authentication is handled through a JWT-based system implemented in src/auth.py. The flow is: 1) User credentials are validated against the database in services/db.py 2) If valid, a JWT token is generated 3) Token is returned to client...",
  "context": [
    {
      "file": "src/auth.py",
      "lines": "0-50"
    },
    {
      "file": "src/models.py",
      "lines": "120-170"
    },
    {
      "file": "services/db.py",
      "lines": "200-250"
    }
  ]
}
```

## Common Workflows

### Workflow 1: Onboard New Developer

```bash
# 1. Upload repo
curl -X POST http://localhost:8000/api/repos/upload \
  -d '{"repo_name": "backend", "files": {...}}'

# 2. Get onboarding summary
curl -X POST http://localhost:8000/api/repos/{repo_id}/analyze \
  -d '{"query": "Create an onboarding guide for new developers"}'

# 3. Chat for specific questions
curl -X POST http://localhost:8000/api/repos/{repo_id}/chat \
  -d '{"message": "What are the main entry points?"}'
```

### Workflow 2: Architecture Refactoring

```bash
# 1. Get architecture assessment
curl -X POST http://localhost:8000/api/repos/{repo_id}/analyze \
  -d '{"query": "What are the main architectural issues?"}'

# 2. Get refactoring strategy
curl -X POST http://localhost:8000/api/repos/{repo_id}/analyze \
  -d '{"query": "How should I refactor this code?"}'

# 3. Trace specific features
curl -X POST http://localhost:8000/api/repos/{repo_id}/chat \
  -d '{"message": "Trace the user authentication flow"}'
```

### Workflow 3: Code Quality Improvement

```bash
# 1. Detect code smells
curl -X POST http://localhost:8000/api/repos/{repo_id}/analyze \
  -d '{"query": "What code smells did you detect?"}'

# 2. Get prioritized fixes
curl -X POST http://localhost:8000/api/repos/{repo_id}/chat \
  -d '{"message": "Which files should I refactor first?"}'

# 3. Generate documentation
curl -X POST http://localhost:8000/api/repos/{repo_id}/analyze \
  -d '{"query": "Generate documentation for this codebase"}'
```

## Troubleshooting

### Backend won't start
```bash
# Check Python version
python --version  # Should be 3.11+

# Check dependencies
pip list | grep fastapi

# Check API key
echo $ANTHROPIC_API_KEY
```

### Embeddings not working
- The backend uses simplified embeddings for demo
- In production, integrate OpenAI embeddings API
- See `EmbeddingStore._get_embedding()` in `backend/main.py`

### Frontend can't reach backend
```bash
# Check backend is running
curl http://localhost:8000/api/health

# Check CORS settings in next.config.js
# Update NEXT_PUBLIC_API_URL if needed
```

### Repository too large
- Current implementation loads files into memory
- For large repos (>100MB), implement chunked processing
- Use database storage instead of in-memory

## Performance Tips

- Keep repository uploads under 50MB
- For large projects, split into multiple sub-repos
- Run analysis during off-peak hours
- Cache results for repeated queries
- Use semantic search for 5+ files

## Next Steps

1. **Extend Language Support**: Add JavaScript, Go, Java analyzers
2. **Database Integration**: Use PostgreSQL for persistent storage
3. **Better Embeddings**: Integrate OpenAI or local embeddings
4. **GitHub Integration**: Direct repo import from GitHub
5. **Collaboration**: Share analysis with team members
6. **CI/CD Integration**: Run analysis in GitHub Actions

## Support & Contributing

- **Issues**: github.com/your-org/dev-brain/issues
- **Discussions**: github.com/your-org/dev-brain/discussions
- **Contributing**: See CONTRIBUTING.md
