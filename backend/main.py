"""
DEV BRAIN — Architecture-Level Code Intelligence
FastAPI Backend with Multi-Agent Orchestration
"""

from fastapi import FastAPI, HTTPException, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional, List, Dict, Any
import os
import json
import hashlib
import asyncio
from datetime import datetime
import networkx as nx
from collections import defaultdict
import re

# LLM & Embeddings
from anthropic import Anthropic
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity

# Code parsing
import ast
import pathlib

app = FastAPI(title="Dev Brain API", version="2.0")

# CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize Anthropic client
client = Anthropic()

# ============================================================================
# DATA MODELS
# ============================================================================

class FileMetadata(BaseModel):
    path: str
    language: str
    lines: int
    complexity_score: float
    functions: List[Dict[str, Any]]
    classes: List[Dict[str, Any]]
    imports: List[str]
    exports: List[str]

class RepositoryState(BaseModel):
    repo_id: str
    repo_name: str
    files: List[FileMetadata]
    embeddings_index: Dict[str, Any]
    graph: Dict[str, Any]
    metrics: Dict[str, Any]
    timestamp: str

class CodeChunk(BaseModel):
    file_path: str
    chunk_id: str
    content: str
    start_line: int
    end_line: int
    embedding: List[float]
    type: str  # "function", "class", "module", "import"

# ============================================================================
# STAGE 1: REPO INTELLIGENCE LAYER
# ============================================================================

class RepoIntelligence:
    """Extracts structural information from code."""
    
    @staticmethod
    def analyze_python_file(file_path: str, content: str) -> Dict[str, Any]:
        """Parse Python file and extract AST-based intelligence."""
        try:
            tree = ast.parse(content)
        except SyntaxError:
            return {"error": "Syntax error", "functions": [], "classes": []}
        
        functions = []
        classes = []
        imports = []
        complexity = 0
        
        for node in ast.walk(tree):
            if isinstance(node, ast.FunctionDef):
                functions.append({
                    "name": node.name,
                    "line": node.lineno,
                    "args": [arg.arg for arg in node.args.args],
                    "body_length": len(node.body),
                    "cyclomatiс_complexity": RepoIntelligence._cyclomatic_complexity(node),
                })
                complexity += RepoIntelligence._cyclomatic_complexity(node)
            
            elif isinstance(node, ast.ClassDef):
                methods = [n.name for n in node.body if isinstance(n, ast.FunctionDef)]
                classes.append({
                    "name": node.name,
                    "line": node.lineno,
                    "methods": methods,
                    "size": len(node.body),
                })
            
            elif isinstance(node, (ast.Import, ast.ImportFrom)):
                if isinstance(node, ast.Import):
                    for alias in node.names:
                        imports.append(alias.name)
                else:
                    imports.append(node.module or "")
        
        lines = len(content.split('\n'))
        return {
            "functions": functions,
            "classes": classes,
            "imports": list(set(imports)),
            "complexity_score": min(100, complexity * 5),  # Normalize
            "lines": lines,
        }
    
    @staticmethod
    def _cyclomatic_complexity(node: ast.AST) -> int:
        """Calculate cyclomatic complexity for a function."""
        complexity = 1
        for child in ast.walk(node):
            if isinstance(child, (ast.If, ast.For, ast.While, ast.ExceptHandler)):
                complexity += 1
            elif isinstance(child, ast.BoolOp):
                complexity += len(child.values) - 1
        return complexity
    
    @staticmethod
    def detect_code_smells(metadata: FileMetadata) -> List[str]:
        """Detect common code smells."""
        smells = []
        
        if metadata.lines > 500:
            smells.append("large_file")
        
        if metadata.complexity_score > 70:
            smells.append("high_complexity")
        
        long_functions = [f for f in metadata.functions if f.get("body_length", 0) > 50]
        if long_functions:
            smells.append(f"long_functions ({len(long_functions)})")
        
        large_classes = [c for c in metadata.classes if c.get("size", 0) > 20]
        if large_classes:
            smells.append(f"large_classes ({len(large_classes)})")
        
        return smells

# ============================================================================
# STAGE 2: EMBEDDING LAYER
# ============================================================================

class EmbeddingStore:
    """Manages embeddings and semantic search."""
    
    def __init__(self):
        self.embeddings = {}  # chunk_id -> embedding vector
        self.chunks = {}  # chunk_id -> CodeChunk
        self.file_index = defaultdict(list)  # file_path -> [chunk_ids]
    
    def embed_file(self, file_path: str, content: str) -> List[CodeChunk]:
        """Create embeddings for file chunks."""
        chunks = self._chunk_file(file_path, content)
        embedded_chunks = []
        
        for chunk in chunks:
            # Use simple embedding (in production: OpenAI embeddings API)
            embedding = self._get_embedding(chunk.content)
            chunk.embedding = embedding
            
            self.embeddings[chunk.chunk_id] = embedding
            self.chunks[chunk.chunk_id] = chunk
            self.file_index[file_path].append(chunk.chunk_id)
            
            embedded_chunks.append(chunk)
        
        return embedded_chunks
    
    def _chunk_file(self, file_path: str, content: str) -> List[CodeChunk]:
        """Split file into semantic chunks."""
        chunks = []
        lines = content.split('\n')
        chunk_size = 50  # lines per chunk
        
        for i in range(0, len(lines), chunk_size):
            chunk_content = '\n'.join(lines[i:i+chunk_size])
            chunk_id = hashlib.md5(f"{file_path}:{i}".encode()).hexdigest()
            
            chunks.append(CodeChunk(
                file_path=file_path,
                chunk_id=chunk_id,
                content=chunk_content,
                start_line=i,
                end_line=min(i + chunk_size, len(lines)),
                embedding=[],
                type="module"
            ))
        
        return chunks
    
    def _get_embedding(self, text: str) -> List[float]:
        """Simple embedding using hash-based approximation."""
        # In production: use OpenAI API or local model
        # For now: return deterministic random vector
        hash_obj = hashlib.md5(text.encode())
        hash_bytes = hash_obj.digest()
        return [float(b) / 255.0 for b in hash_bytes[:16]]
    
    def semantic_search(self, query: str, top_k: int = 5) -> List[CodeChunk]:
        """Search for semantically similar code chunks."""
        query_embedding = self._get_embedding(query)
        
        similarities = {}
        for chunk_id, embedding in self.embeddings.items():
            # Simple similarity (cosine would be better in production)
            similarity = sum(a * b for a, b in zip(query_embedding, embedding)) / (len(query_embedding) + 0.1)
            similarities[chunk_id] = similarity
        
        top_chunk_ids = sorted(similarities.items(), key=lambda x: x[1], reverse=True)[:top_k]
        return [self.chunks[cid] for cid, _ in top_chunk_ids]

# ============================================================================
# STAGE 3: KNOWLEDGE GRAPH LAYER
# ============================================================================

class KnowledgeGraph:
    """Builds dependency and architecture graph."""
    
    def __init__(self):
        self.graph = nx.DiGraph()
        self.file_nodes = set()
        self.import_edges = []
        self.circular_deps = []
    
    def add_file(self, file_path: str, metadata: FileMetadata):
        """Add file node to graph."""
        self.graph.add_node(file_path, 
            lines=metadata.lines,
            complexity=metadata.complexity_score,
            functions=len(metadata.functions),
            classes=len(metadata.classes)
        )
        self.file_nodes.add(file_path)
    
    def add_import(self, from_file: str, to_file: str, module_name: str):
        """Add import edge."""
        if from_file != to_file:  # Ignore self-imports
            self.graph.add_edge(from_file, to_file, label=module_name)
            self.import_edges.append((from_file, to_file, module_name))
    
    def detect_circular_dependencies(self) -> List[List[str]]:
        """Find circular dependency cycles."""
        cycles = list(nx.simple_cycles(self.graph))
        self.circular_deps = [c for c in cycles if len(c) > 1]
        return self.circular_deps
    
    def get_architecture_summary(self) -> Dict[str, Any]:
        """Generate architecture metrics."""
        return {
            "num_files": len(self.file_nodes),
            "num_edges": len(self.import_edges),
            "circular_dependencies": len(self.circular_deps),
            "avg_complexity": np.mean([d.get("complexity", 0) for _, d in self.graph.nodes(data=True)]),
            "max_complexity": max([d.get("complexity", 0) for _, d in self.graph.nodes(data=True)] or [0]),
        }
    
    def to_json(self) -> Dict[str, Any]:
        """Convert graph to JSON for frontend visualization."""
        nodes = []
        edges = []
        
        for node, data in self.graph.nodes(data=True):
            nodes.append({
                "id": node,
                "label": pathlib.Path(node).name,
                "complexity": data.get("complexity", 0),
                "lines": data.get("lines", 0),
            })
        
        for from_file, to_file, data in self.graph.edges(data=True):
            edges.append({
                "source": from_file,
                "target": to_file,
                "label": data.get("label", ""),
            })
        
        return {"nodes": nodes, "edges": edges}

# ============================================================================
# STAGE 4: MULTI-AGENT INTELLIGENCE
# ============================================================================

class MasterOrchestrator:
    """Routes analysis to specialized agents."""
    
    def __init__(self, repo_state: RepositoryState):
        self.repo_state = repo_state
        self.agents = {
            "architect": ArchitectureAnalyst(),
            "quality": CodeQualityAgent(),
            "refactor": RefactorStrategist(),
            "documentation": DocumentationAgent(),
            "tracer": FeatureTracerAgent(),
        }
    
    async def analyze(self, query: str) -> Dict[str, Any]:
        """Route query to appropriate agent(s)."""
        
        # Determine intent
        intent = self._classify_intent(query)
        
        results = {}
        
        if "architecture" in intent or "structure" in intent:
            results["architecture"] = await self.agents["architect"].analyze(self.repo_state)
        
        if "quality" in intent or "smell" in intent:
            results["quality"] = await self.agents["quality"].analyze(self.repo_state)
        
        if "refactor" in intent or "improve" in intent:
            results["refactor"] = await self.agents["refactor"].analyze(self.repo_state)
        
        if "trace" in intent or "flow" in intent:
            results["trace"] = await self.agents["tracer"].analyze(query, self.repo_state)
        
        if "document" in intent or "explain" in intent:
            results["documentation"] = await self.agents["documentation"].analyze(self.repo_state)
        
        return results
    
    def _classify_intent(self, query: str) -> List[str]:
        """Simple intent classification."""
        query_lower = query.lower()
        intents = []
        
        if any(word in query_lower for word in ["architecture", "structure", "design", "layout"]):
            intents.append("architecture")
        if any(word in query_lower for word in ["quality", "smell", "problem", "issue"]):
            intents.append("quality")
        if any(word in query_lower for word in ["refactor", "improve", "split", "extract"]):
            intents.append("refactor")
        if any(word in query_lower for word in ["trace", "flow", "call", "path"]):
            intents.append("trace")
        if any(word in query_lower for word in ["document", "explain", "summary", "api"]):
            intents.append("document")
        
        return intents if intents else ["architecture"]

class ArchitectureAnalyst:
    """Analyzes system architecture and coupling."""
    
    async def analyze(self, repo_state: RepositoryState) -> Dict[str, Any]:
        graph_data = json.loads(json.dumps(repo_state.metrics.get("graph", {}), default=str))
        
        prompt = f"""Analyze this codebase architecture:

Files: {len(repo_state.files)}
Total Lines: {sum(f.lines for f in repo_state.files)}
Average Complexity: {repo_state.metrics.get('avg_complexity', 0):.1f}

Top Files by Complexity:
{json.dumps([{"path": f.path, "complexity": f.complexity_score} for f in sorted(repo_state.files, key=lambda x: x.complexity_score, reverse=True)[:5]], indent=2)}

Provide:
1. Overall architecture assessment
2. Tight coupling issues (if any)
3. Module organization suggestions
4. Suggested refactoring priorities"""
        
        response = client.messages.create(
            model="claude-opus-4-5-20251101",
            max_tokens=1000,
            messages=[{"role": "user", "content": prompt}]
        )
        
        return {
            "assessment": response.content[0].text,
            "metrics": repo_state.metrics,
        }

class CodeQualityAgent:
    """Detects code smells and quality issues."""
    
    async def analyze(self, repo_state: RepositoryState) -> Dict[str, Any]:
        smells_by_file = {}
        for file_meta in repo_state.files:
            smells = RepoIntelligence.detect_code_smells(file_meta)
            if smells:
                smells_by_file[file_meta.path] = smells
        
        prompt = f"""Review these code quality issues:

{json.dumps(smells_by_file, indent=2)}

Provide:
1. Priority ranking of issues
2. Specific remediation steps
3. Expected impact on codebase
4. Quick wins to address first"""
        
        response = client.messages.create(
            model="claude-opus-4-5-20251101",
            max_tokens=1000,
            messages=[{"role": "user", "content": prompt}]
        )
        
        return {
            "smells": smells_by_file,
            "recommendations": response.content[0].text,
        }

class RefactorStrategist:
    """Suggests refactoring strategies."""
    
    async def analyze(self, repo_state: RepositoryState) -> Dict[str, Any]:
        large_files = [f for f in repo_state.files if f.lines > 300]
        complex_files = [f for f in repo_state.files if f.complexity_score > 60]
        
        prompt = f"""Generate refactoring strategies:

Large Files (>300 LOC): {[f.path for f in large_files]}
Complex Files: {[f.path for f in complex_files]}

Suggest:
1. File splitting strategies
2. Function extraction opportunities
3. Design pattern improvements
4. Modularization plan"""
        
        response = client.messages.create(
            model="claude-opus-4-5-20251101",
            max_tokens=1000,
            messages=[{"role": "user", "content": prompt}]
        )
        
        return {
            "strategy": response.content[0].text,
            "priority_files": [f.path for f in large_files + complex_files],
        }

class DocumentationAgent:
    """Auto-generates documentation."""
    
    async def analyze(self, repo_state: RepositoryState) -> Dict[str, Any]:
        file_summary = f"""Generate documentation:

Project: {repo_state.repo_name}
Files: {len(repo_state.files)}
Languages: {set(f.language for f in repo_state.files)}

Key Files:
{json.dumps([{"path": f.path, "functions": len(f.functions), "classes": len(f.classes)} for f in repo_state.files[:10]], indent=2)}

Create:
1. README structure
2. API documentation outline
3. Architecture diagram description
4. Onboarding guide"""
        
        response = client.messages.create(
            model="claude-opus-4-5-20251101",
            max_tokens=1200,
            messages=[{"role": "user", "content": file_summary}]
        )
        
        return {
            "documentation": response.content[0].text,
        }

class FeatureTracerAgent:
    """Traces feature flow across files."""
    
    async def analyze(self, query: str, repo_state: RepositoryState) -> Dict[str, Any]:
        prompt = f"""Trace this feature across the codebase:

Feature Query: {query}
Available Files: {[f.path for f in repo_state.files[:20]]}

Show:
1. Entry points
2. Call chain
3. Data flow
4. Dependencies touched"""
        
        response = client.messages.create(
            model="claude-opus-4-5-20251101",
            max_tokens=1000,
            messages=[{"role": "user", "content": prompt}]
        )
        
        return {
            "trace": response.content[0].text,
        }

# ============================================================================
# GLOBAL STATE
# ============================================================================

repos: Dict[str, RepositoryState] = {}
embedding_store = EmbeddingStore()
knowledge_graph = KnowledgeGraph()

# ============================================================================
# API ENDPOINTS
# ============================================================================

@app.post("/api/repos/upload")
async def upload_repo(repo_name: str, files: Dict[str, str], background_tasks: BackgroundTasks):
    """
    Upload and analyze a repository.
    
    files: {file_path: content, ...}
    """
    repo_id = hashlib.md5(repo_name.encode()).hexdigest()[:12]
    
    # Process files
    file_metadata = []
    for file_path, content in files.items():
        if file_path.endswith('.py'):
            lang = 'python'
            analysis = RepoIntelligence.analyze_python_file(file_path, content)
        else:
            continue  # Skip non-Python for now
        
        metadata = FileMetadata(
            path=file_path,
            language=lang,
            lines=analysis.get('lines', 0),
            complexity_score=analysis.get('complexity_score', 0),
            functions=analysis.get('functions', []),
            classes=analysis.get('classes', []),
            imports=analysis.get('imports', []),
            exports=[]
        )
        
        file_metadata.append(metadata)
        
        # Add to knowledge graph
        knowledge_graph.add_file(file_path, metadata)
        
        # Embed file
        background_tasks.add_task(embedding_store.embed_file, file_path, content)
    
    # Build import graph
    for file_meta in file_metadata:
        for import_name in file_meta.imports:
            # Simple heuristic: find matching file
            for other_file in file_metadata:
                if import_name.split('.')[0] in other_file.path:
                    knowledge_graph.add_import(file_meta.path, other_file.path, import_name)
                    break
    
    # Detect circular deps
    knowledge_graph.detect_circular_dependencies()
    
    # Create repo state
    repo_state = RepositoryState(
        repo_id=repo_id,
        repo_name=repo_name,
        files=file_metadata,
        embeddings_index={},
        graph=knowledge_graph.to_json(),
        metrics={
            "total_files": len(file_metadata),
            "total_lines": sum(f.lines for f in file_metadata),
            "avg_complexity": np.mean([f.complexity_score for f in file_metadata]) if file_metadata else 0,
            "circular_dependencies": knowledge_graph.circular_deps,
            "graph": knowledge_graph.to_json(),
        },
        timestamp=datetime.now().isoformat()
    )
    
    repos[repo_id] = repo_state
    
    return {
        "repo_id": repo_id,
        "files_analyzed": len(file_metadata),
        "message": "Repository uploaded and analyzed"
    }

@app.get("/api/repos/{repo_id}")
async def get_repo(repo_id: str):
    """Get repository analysis."""
    if repo_id not in repos:
        raise HTTPException(status_code=404, detail="Repository not found")
    
    repo_state = repos[repo_id]
    return {
        "repo_id": repo_state.repo_id,
        "repo_name": repo_state.repo_name,
        "files": [f.dict() for f in repo_state.files],
        "metrics": repo_state.metrics,
        "graph": repo_state.graph,
    }

@app.post("/api/repos/{repo_id}/analyze")
async def analyze_repo(repo_id: str, query: str):
    """Run multi-agent analysis."""
    if repo_id not in repos:
        raise HTTPException(status_code=404, detail="Repository not found")
    
    repo_state = repos[repo_id]
    orchestrator = MasterOrchestrator(repo_state)
    
    results = await orchestrator.analyze(query)
    
    return {
        "query": query,
        "analysis": results,
    }

@app.post("/api/repos/{repo_id}/chat")
async def chat(repo_id: str, message: str):
    """Chat with code-aware context."""
    if repo_id not in repos:
        raise HTTPException(status_code=404, detail="Repository not found")
    
    repo_state = repos[repo_id]
    
    # Semantic search
    relevant_chunks = embedding_store.semantic_search(message, top_k=5)
    context = "\n".join([f"File: {c.file_path}\n{c.content}" for c in relevant_chunks])
    
    prompt = f"""You are an expert software architect analyzing a codebase.

Relevant Code Context:
{context}

Repository Stats:
- Files: {len(repo_state.files)}
- Total Lines: {sum(f.lines for f in repo_state.files)}
- Avg Complexity: {repo_state.metrics['avg_complexity']:.1f}

User Question: {message}

Provide detailed, architecture-aware response."""
    
    response = client.messages.create(
        model="claude-opus-4-5-20251101",
        max_tokens=1500,
        messages=[{"role": "user", "content": prompt}]
    )
    
    return {
        "message": message,
        "response": response.content[0].text,
        "context": [
            {
                "file": c.file_path,
                "lines": f"{c.start_line}-{c.end_line}"
            } for c in relevant_chunks
        ]
    }

@app.get("/api/health")
async def health():
    """Health check."""
    return {"status": "ok", "repos": len(repos)}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
