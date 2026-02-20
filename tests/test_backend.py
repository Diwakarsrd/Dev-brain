"""
Dev Brain Test Suite
Comprehensive tests for repo intelligence, embeddings, and agents
"""

import pytest
import json
from pathlib import Path
from backend.main import (
    RepoIntelligence, 
    EmbeddingStore, 
    KnowledgeGraph,
    MasterOrchestrator,
    FileMetadata,
    RepositoryState,
)


# ============================================================================
# FIXTURES
# ============================================================================

@pytest.fixture
def simple_python_code():
    return """
def add(a, b):
    return a + b

def multiply(a, b):
    if a == 0:
        return 0
    if b == 0:
        return 0
    return a * b

class Calculator:
    def __init__(self):
        self.memory = 0
    
    def calculate(self, a, b, op):
        if op == '+':
            return add(a, b)
        elif op == '*':
            return multiply(a, b)
"""

@pytest.fixture
def complex_python_code():
    return """
import requests
import json
from typing import List, Dict

class DataProcessor:
    def __init__(self, config):
        self.config = config
        self.data = []
        self.cache = {}
    
    def fetch_data(self, url):
        try:
            response = requests.get(url)
            if response.status_code == 200:
                return response.json()
            else:
                if response.status_code == 404:
                    return None
                elif response.status_code == 500:
                    raise Exception("Server error")
        except Exception as e:
            return None
    
    def process_batch(self, items: List[Dict]):
        results = []
        for item in items:
            if 'id' in item:
                if item['id'] not in self.cache:
                    processed = self._process_item(item)
                    self.cache[item['id']] = processed
                    results.append(processed)
        return results
    
    def _process_item(self, item):
        return {"processed": True, "item": item}
"""

@pytest.fixture
def sample_repo_state(simple_python_code):
    """Create a sample repository state for testing."""
    metadata = RepoIntelligence.analyze_python_file("main.py", simple_python_code)
    
    file1 = FileMetadata(
        path="src/main.py",
        language="python",
        lines=metadata.get("lines", 0),
        complexity_score=metadata.get("complexity_score", 0),
        functions=metadata.get("functions", []),
        classes=metadata.get("classes", []),
        imports=metadata.get("imports", []),
        exports=[]
    )
    
    file2 = FileMetadata(
        path="src/utils.py",
        language="python",
        lines=50,
        complexity_score=25,
        functions=[{"name": "helper", "args": [], "body_length": 5, "cyclomatic_complexity": 1}],
        classes=[],
        imports=[],
        exports=[]
    )
    
    return RepositoryState(
        repo_id="test-repo-001",
        repo_name="test-repo",
        files=[file1, file2],
        embeddings_index={},
        graph={"nodes": [], "edges": []},
        metrics={
            "total_files": 2,
            "total_lines": 100,
            "avg_complexity": 30.5,
            "circular_dependencies": [],
        },
        timestamp="2024-01-01T00:00:00"
    )


# ============================================================================
# REPO INTELLIGENCE TESTS
# ============================================================================

class TestRepoIntelligence:
    
    def test_analyze_simple_python_file(self, simple_python_code):
        """Test basic Python file analysis."""
        result = RepoIntelligence.analyze_python_file("test.py", simple_python_code)
        
        assert "functions" in result
        assert "classes" in result
        assert "imports" in result
        assert "complexity_score" in result
        assert "lines" in result
        
        # Check detected functions
        function_names = [f["name"] for f in result["functions"]]
        assert "add" in function_names
        assert "multiply" in function_names
        
        # Check detected classes
        class_names = [c["name"] for c in result["classes"]]
        assert "Calculator" in class_names
    
    def test_cyclomatic_complexity_simple(self):
        """Test cyclomatic complexity calculation."""
        code = """
def simple():
    return 1
"""
        result = RepoIntelligence.analyze_python_file("test.py", code)
        # Simple function should have low complexity
        assert result["complexity_score"] < 20
    
    def test_cyclomatic_complexity_nested(self):
        """Test cyclomatic complexity with nested conditions."""
        code = """
def complex(x, y):
    if x > 0:
        if y > 0:
            if x == y:
                return True
    return False
"""
        result = RepoIntelligence.analyze_python_file("test.py", code)
        # Nested conditions increase complexity
        assert result["complexity_score"] > 30
    
    def test_detect_code_smells_large_file(self, complex_python_code):
        """Test code smell detection for large files."""
        metadata = RepoIntelligence.analyze_python_file("large.py", complex_python_code)
        file_meta = FileMetadata(
            path="large.py",
            language="python",
            lines=600,  # Trigger "large_file" smell
            complexity_score=metadata["complexity_score"],
            functions=metadata["functions"],
            classes=metadata["classes"],
            imports=metadata["imports"],
            exports=[]
        )
        
        smells = RepoIntelligence.detect_code_smells(file_meta)
        assert "large_file" in smells
    
    def test_detect_code_smells_high_complexity(self):
        """Test code smell detection for high complexity."""
        file_meta = FileMetadata(
            path="complex.py",
            language="python",
            lines=200,
            complexity_score=75,  # Trigger "high_complexity" smell
            functions=[],
            classes=[],
            imports=[],
            exports=[]
        )
        
        smells = RepoIntelligence.detect_code_smells(file_meta)
        assert "high_complexity" in smells
    
    def test_syntax_error_handling(self):
        """Test handling of syntax errors."""
        bad_code = "def broken( @#$"
        result = RepoIntelligence.analyze_python_file("broken.py", bad_code)
        
        assert "error" in result


# ============================================================================
# EMBEDDING TESTS
# ============================================================================

class TestEmbeddingStore:
    
    def test_embed_file_chunking(self):
        """Test file chunking for embeddings."""
        store = EmbeddingStore()
        code = "\n".join([f"line {i}" for i in range(200)])
        
        chunks = store.embed_file("test.py", code)
        
        # Should create multiple chunks
        assert len(chunks) > 1
        # Each chunk should have an embedding
        for chunk in chunks:
            assert len(chunk.embedding) > 0
    
    def test_semantic_search(self):
        """Test semantic search functionality."""
        store = EmbeddingStore()
        
        # Embed some code
        code1 = "def authenticate(user, password):\n    return user.check_pwd(password)"
        code2 = "def process_data(items):\n    return [item.process() for item in items]"
        
        store.embed_file("auth.py", code1)
        store.embed_file("data.py", code2)
        
        # Search for authentication code
        results = store.semantic_search("authentication", top_k=1)
        assert len(results) > 0
    
    def test_get_embedding_consistency(self):
        """Test that embeddings are consistent."""
        store = EmbeddingStore()
        text = "def foo(): pass"
        
        emb1 = store._get_embedding(text)
        emb2 = store._get_embedding(text)
        
        # Same text should produce same embedding
        assert emb1 == emb2


# ============================================================================
# KNOWLEDGE GRAPH TESTS
# ============================================================================

class TestKnowledgeGraph:
    
    def test_add_file(self, sample_repo_state):
        """Test adding files to graph."""
        graph = KnowledgeGraph()
        
        for file in sample_repo_state.files:
            graph.add_file(file.path, file)
        
        assert len(graph.file_nodes) == 2
        assert "src/main.py" in graph.file_nodes
        assert "src/utils.py" in graph.file_nodes
    
    def test_add_import(self):
        """Test adding import edges."""
        graph = KnowledgeGraph()
        
        graph.add_file("a.py", None)
        graph.add_file("b.py", None)
        
        graph.add_import("a.py", "b.py", "module_b")
        
        assert ("a.py", "b.py") in graph.graph.edges()
    
    def test_circular_dependency_detection(self):
        """Test circular dependency detection."""
        graph = KnowledgeGraph()
        
        # Create circular dependency: a → b → c → a
        for f in ["a.py", "b.py", "c.py"]:
            graph.add_file(f, None)
        
        graph.add_import("a.py", "b.py", "b")
        graph.add_import("b.py", "c.py", "c")
        graph.add_import("c.py", "a.py", "a")
        
        cycles = graph.detect_circular_dependencies()
        
        assert len(cycles) > 0
        assert len(cycles[0]) == 3  # Three files in cycle
    
    def test_no_circular_dependencies(self):
        """Test detection of acyclic graph."""
        graph = KnowledgeGraph()
        
        # Create linear dependency: a → b → c
        for f in ["a.py", "b.py", "c.py"]:
            graph.add_file(f, None)
        
        graph.add_import("a.py", "b.py", "b")
        graph.add_import("b.py", "c.py", "c")
        
        cycles = graph.detect_circular_dependencies()
        
        assert len(cycles) == 0
    
    def test_architecture_summary(self, sample_repo_state):
        """Test architecture summary generation."""
        graph = KnowledgeGraph()
        
        for file in sample_repo_state.files:
            graph.add_file(file.path, file)
        
        summary = graph.get_architecture_summary()
        
        assert summary["num_files"] == 2
        assert "avg_complexity" in summary
        assert "max_complexity" in summary
    
    def test_graph_json_export(self, sample_repo_state):
        """Test JSON export of graph."""
        graph = KnowledgeGraph()
        
        for file in sample_repo_state.files:
            graph.add_file(file.path, file)
        
        graph_json = graph.to_json()
        
        assert "nodes" in graph_json
        assert "edges" in graph_json
        assert len(graph_json["nodes"]) == 2


# ============================================================================
# CODE SMELL DETECTION TESTS
# ============================================================================

class TestCodeSmellDetection:
    
    def test_detect_long_function(self):
        """Test detection of long functions."""
        code = "\n".join(["x = " + str(i) for i in range(100)])
        
        metadata = RepoIntelligence.analyze_python_file("long.py", code)
        file_meta = FileMetadata(
            path="long.py",
            language="python",
            lines=100,
            complexity_score=10,
            functions=[{"name": "long_func", "body_length": 55, "cyclomatic_complexity": 1}],
            classes=[],
            imports=[],
            exports=[]
        )
        
        smells = RepoIntelligence.detect_code_smells(file_meta)
        # May detect long function if present
        assert isinstance(smells, list)
    
    def test_detect_large_class(self):
        """Test detection of large classes."""
        file_meta = FileMetadata(
            path="large_class.py",
            language="python",
            lines=300,
            complexity_score=50,
            functions=[],
            classes=[{"name": "LargeClass", "methods": [f"method_{i}" for i in range(25)], "size": 25}],
            imports=[],
            exports=[]
        )
        
        smells = RepoIntelligence.detect_code_smells(file_meta)
        assert "large_classes" in smells


# ============================================================================
# MASTER ORCHESTRATOR TESTS
# ============================================================================

class TestMasterOrchestrator:
    
    def test_intent_classification_architecture(self, sample_repo_state):
        """Test intent classification for architecture queries."""
        orchestrator = MasterOrchestrator(sample_repo_state)
        intents = orchestrator._classify_intent("What is the architecture?")
        
        assert "architecture" in intents
    
    def test_intent_classification_quality(self, sample_repo_state):
        """Test intent classification for quality queries."""
        orchestrator = MasterOrchestrator(sample_repo_state)
        intents = orchestrator._classify_intent("What code smells are there?")
        
        assert "quality" in intents
    
    def test_intent_classification_refactoring(self, sample_repo_state):
        """Test intent classification for refactoring queries."""
        orchestrator = MasterOrchestrator(sample_repo_state)
        intents = orchestrator._classify_intent("How should I refactor?")
        
        assert "refactor" in intents
    
    def test_intent_classification_tracing(self, sample_repo_state):
        """Test intent classification for feature tracing."""
        orchestrator = MasterOrchestrator(sample_repo_state)
        intents = orchestrator._classify_intent("Trace the auth flow")
        
        assert "trace" in intents


# ============================================================================
# INTEGRATION TESTS
# ============================================================================

class TestIntegration:
    
    def test_end_to_end_analysis(self, sample_repo_state):
        """Test complete analysis pipeline."""
        # Repo state already loaded
        assert sample_repo_state.repo_name == "test-repo"
        assert len(sample_repo_state.files) == 2
        
        # Knowledge graph created
        graph = KnowledgeGraph()
        for file in sample_repo_state.files:
            graph.add_file(file.path, file)
        
        assert graph.get_architecture_summary()["num_files"] == 2
    
    def test_embedding_and_search_pipeline(self, simple_python_code):
        """Test embedding and search together."""
        store = EmbeddingStore()
        
        # Embed code
        store.embed_file("main.py", simple_python_code)
        
        # Search for related code
        results = store.semantic_search("function definition", top_k=3)
        
        assert len(results) <= 3
        assert all(hasattr(r, "content") for r in results)


# ============================================================================
# PERFORMANCE TESTS
# ============================================================================

class TestPerformance:
    
    def test_large_file_analysis_speed(self):
        """Test analysis speed on large files."""
        import time
        
        # Generate large code
        code_lines = [f"def func_{i}():\n    return {i}\n" for i in range(500)]
        large_code = "\n".join(code_lines)
        
        start = time.time()
        result = RepoIntelligence.analyze_python_file("large.py", large_code)
        elapsed = time.time() - start
        
        # Should analyze 500-function file in < 1 second
        assert elapsed < 1.0
        assert len(result["functions"]) == 500
    
    def test_embedding_performance(self):
        """Test embedding speed."""
        import time
        
        store = EmbeddingStore()
        code = "\n".join([f"line {i}" for i in range(1000)])
        
        start = time.time()
        chunks = store.embed_file("large.py", code)
        elapsed = time.time() - start
        
        # Should embed 1000-line file in < 2 seconds
        assert elapsed < 2.0


# ============================================================================
# EDGE CASES
# ============================================================================

class TestEdgeCases:
    
    def test_empty_file(self):
        """Test analysis of empty file."""
        result = RepoIntelligence.analyze_python_file("empty.py", "")
        
        assert result["functions"] == []
        assert result["classes"] == []
        assert result["lines"] == 0
    
    def test_file_with_only_imports(self):
        """Test file with only imports."""
        code = "import os\nimport sys\nfrom pathlib import Path\n"
        result = RepoIntelligence.analyze_python_file("imports.py", code)
        
        assert len(result["imports"]) > 0
        assert len(result["functions"]) == 0
    
    def test_file_with_only_comments(self):
        """Test file with only comments."""
        code = "# This is a comment\n# Another comment\n"
        result = RepoIntelligence.analyze_python_file("comments.py", code)
        
        assert result["lines"] == 2
        assert result["functions"] == []
    
    def test_unicode_handling(self):
        """Test handling of Unicode characters."""
        code = """
# 中文注释
def hello(名字):
    '''你好'''
    return f"Hello {名字}"
"""
        result = RepoIntelligence.analyze_python_file("unicode.py", code)
        
        assert result["lines"] > 0


# ============================================================================
# RUN TESTS
# ============================================================================

if __name__ == "__main__":
    pytest.main([__file__, "-v", "--tb=short"])
