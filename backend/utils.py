"""
Dev Brain Utilities
Advanced analysis helpers, visualization generators, and export tools
"""

import json
import csv
from typing import Dict, List, Any, Tuple
from pathlib import Path
from collections import defaultdict
import statistics


class MetricsCalculator:
    """Calculate advanced code metrics."""
    
    @staticmethod
    def calculate_maintainability_index(file_metadata) -> float:
        """
        Calculate Maintainability Index (0-100).
        Higher is better (easier to maintain).
        
        Formula: 171 - 5.2*ln(Halstead Volume) - 0.23*Cyclomatic - 50*sin(sqrt(2.4*LOC%))
        
        Simplified version:
        """
        lines = file_metadata.lines
        complexity = file_metadata.complexity_score
        
        if lines == 0:
            return 100
        
        # Simplified calculation
        score = 100 - (complexity * 0.5) - (lines / 50)
        return max(0, min(100, score))
    
    @staticmethod
    def calculate_coupling(graph, file_path: str) -> Dict[str, Any]:
        """
        Calculate afferent and efferent coupling.
        
        Afferent (fan-in): Number of files that depend on this file
        Efferent (fan-out): Number of files this file depends on
        """
        afferent = len(list(graph.in_edges(file_path)))
        efferent = len(list(graph.out_edges(file_path)))
        instability = efferent / (afferent + efferent) if (afferent + efferent) > 0 else 0
        
        return {
            "afferent_coupling": afferent,
            "efferent_coupling": efferent,
            "instability_index": round(instability, 2),  # 0 = stable, 1 = unstable
        }
    
    @staticmethod
    def calculate_cohesion(file_metadata) -> float:
        """
        Estimate cohesion based on class and function count.
        Higher = better (more cohesive).
        """
        num_functions = len(file_metadata.functions)
        num_classes = len(file_metadata.classes)
        
        if num_functions + num_classes == 0:
            return 100
        
        # Cohesion is high when functions/classes are few (focused)
        total_items = num_functions + num_classes
        if total_items <= 3:
            return 95
        elif total_items <= 10:
            return 80
        elif total_items <= 20:
            return 60
        else:
            return 40
    
    @staticmethod
    def technical_debt_estimate(repo_state) -> Dict[str, Any]:
        """
        Estimate technical debt based on code smells.
        Returns estimated hours to fix.
        """
        debt_hours = 0
        issues = []
        
        for file_meta in repo_state.files:
            # Large files: ~1 hour per 500 lines
            if file_meta.lines > 500:
                hours = file_meta.lines / 500
                debt_hours += hours
                issues.append(f"{file_meta.path}: {hours:.1f}h (large file)")
            
            # High complexity: ~2 hours per 50 complexity points
            if file_meta.complexity_score > 50:
                hours = (file_meta.complexity_score - 50) / 25
                debt_hours += hours
                issues.append(f"{file_meta.path}: {hours:.1f}h (high complexity)")
            
            # Long functions: ~0.5 hours each
            long_functions = len([f for f in file_meta.functions 
                                 if f.get("body_length", 0) > 50])
            debt_hours += long_functions * 0.5
            if long_functions > 0:
                issues.append(f"{file_meta.path}: {long_functions * 0.5:.1f}h ({long_functions} long functions)")
        
        return {
            "total_hours_estimated": round(debt_hours, 1),
            "issues": issues,
            "priority_order": sorted(issues, key=lambda x: float(x.split(": ")[1].split("h")[0]), reverse=True),
        }


class ReportGenerator:
    """Generate various report formats."""
    
    @staticmethod
    def generate_markdown_report(repo_state, analysis_results) -> str:
        """Generate comprehensive markdown report."""
        
        report = f"""# Code Analysis Report: {repo_state.repo_name}

**Generated:** {repo_state.timestamp}

## Executive Summary

| Metric | Value |
|--------|-------|
| Total Files | {len(repo_state.files)} |
| Total Lines of Code | {sum(f.lines for f in repo_state.files):,} |
| Average Complexity | {repo_state.metrics['avg_complexity']:.1f}/100 |
| Circular Dependencies | {len(repo_state.metrics['circular_dependencies'])} |

## Key Findings

### Architecture

{analysis_results.get('architecture', {}).get('assessment', 'No assessment available.')}

### Code Quality

{analysis_results.get('quality', {}).get('recommendations', 'No quality analysis available.')}

### Refactoring Strategy

{analysis_results.get('refactor', {}).get('strategy', 'No refactoring recommendations.')}

## File-Level Analysis

### Most Complex Files

| File | Complexity | LOC | Functions | Classes |
|------|------------|-----|-----------|---------|
"""
        
        complex_files = sorted(repo_state.files, 
                              key=lambda f: f.complexity_score, 
                              reverse=True)[:10]
        
        for file in complex_files:
            report += f"| {file.path} | {file.complexity_score:.1f} | {file.lines} | {len(file.functions)} | {len(file.classes)} |\n"
        
        report += "\n### Largest Files\n\n| File | LOC | Complexity | Functions |\n|------|-----|-----------|----------|\n"
        
        large_files = sorted(repo_state.files, key=lambda f: f.lines, reverse=True)[:10]
        for file in large_files:
            report += f"| {file.path} | {file.lines} | {file.complexity_score:.1f} | {len(file.functions)} |\n"
        
        return report
    
    @staticmethod
    def generate_csv_report(repo_state) -> str:
        """Generate CSV export of metrics."""
        
        rows = []
        rows.append(["File Path", "Language", "Lines", "Complexity", "Functions", "Classes", "Imports"])
        
        for file in repo_state.files:
            rows.append([
                file.path,
                file.language,
                file.lines,
                f"{file.complexity_score:.1f}",
                len(file.functions),
                len(file.classes),
                len(file.imports),
            ])
        
        csv_str = ""
        for row in rows:
            csv_str += ",".join(str(v) for v in row) + "\n"
        
        return csv_str
    
    @staticmethod
    def generate_json_export(repo_state, analysis_results) -> str:
        """Generate JSON export for programmatic access."""
        
        export = {
            "metadata": {
                "repo_name": repo_state.repo_name,
                "repo_id": repo_state.repo_id,
                "timestamp": repo_state.timestamp,
                "total_files": len(repo_state.files),
                "total_lines": sum(f.lines for f in repo_state.files),
            },
            "metrics": repo_state.metrics,
            "files": [
                {
                    "path": f.path,
                    "language": f.language,
                    "lines": f.lines,
                    "complexity": f.complexity_score,
                    "functions": f.functions,
                    "classes": f.classes,
                    "imports": f.imports,
                } for f in repo_state.files
            ],
            "analysis": analysis_results,
        }
        
        return json.dumps(export, indent=2)


class CircularDependencyAnalyzer:
    """Advanced circular dependency analysis."""
    
    @staticmethod
    def prioritize_cycles(cycles: List[List[str]]) -> List[Dict[str, Any]]:
        """
        Prioritize cycles by complexity and breakability.
        """
        
        prioritized = []
        
        for cycle in cycles:
            # Cycle length (shorter is simpler to fix)
            length = len(cycle)
            
            # Cycle complexity (number of unique modules)
            unique_modules = len(set(Path(f).parent for f in cycle))
            
            # Break points (edges that could break the cycle)
            break_points = []
            for i, node in enumerate(cycle):
                next_node = cycle[(i + 1) % len(cycle)]
                break_points.append(f"{Path(node).name} -> {Path(next_node).name}")
            
            prioritized.append({
                "cycle": [Path(f).name for f in cycle],
                "length": length,
                "unique_modules": unique_modules,
                "break_points": break_points,
                "difficulty_score": length * unique_modules,  # Higher = harder to break
            })
        
        # Sort by difficulty (easier to fix first)
        return sorted(prioritized, key=lambda x: x["difficulty_score"])
    
    @staticmethod
    def suggest_breaks(cycle: List[str]) -> List[str]:
        """
        Suggest which import to break to resolve cycle.
        """
        
        suggestions = []
        
        # Simple strategy: suggest breaking the "weakest" link
        # In a real implementation, analyze import patterns
        for i, node in enumerate(cycle):
            next_node = cycle[(i + 1) % len(cycle)]
            suggestions.append(
                f"Break: {Path(node).name} -> {Path(next_node).name} "
                f"(move {Path(next_node).stem} module to separate package)"
            )
        
        return suggestions


class DeadCodeDetector:
    """Enhanced dead code detection."""
    
    @staticmethod
    def find_unused_files(repo_state, knowledge_graph) -> List[str]:
        """
        Find files that are never imported.
        """
        
        all_files = {f.path for f in repo_state.files}
        imported_files = set()
        
        # Collect all imported files from import edges
        for node in knowledge_graph.graph.nodes():
            for successor in knowledge_graph.graph.successors(node):
                imported_files.add(successor)
        
        # Entry points (usually __main__.py, main.py, etc.)
        entry_points = {f.path for f in repo_state.files 
                       if any(name in f.path for name in ['__main__', 'main.py', 'app.py', 'run.py'])}
        
        # Unused = not imported and not entry point
        unused = all_files - imported_files - entry_points
        
        return sorted(unused)
    
    @staticmethod
    def find_unused_functions(file_metadata) -> List[str]:
        """
        Find functions never called (basic heuristic).
        Note: This is conservative and may have false positives.
        """
        
        # In a real implementation, would analyze function calls via AST
        # For now, flag functions that look like internal helpers but have no known callers
        
        unused = []
        
        for func in file_metadata.functions:
            # Flag functions with underscore prefix and no references
            if func["name"].startswith("_") and func["body_length"] < 10:
                unused.append(func["name"])
        
        return unused


class DependencyAnalyzer:
    """Analyze dependency patterns and structures."""
    
    @staticmethod
    def find_god_modules(repo_state) -> List[Dict[str, Any]]:
        """
        Find "god modules" - files with too many responsibilities.
        """
        
        god_modules = []
        
        for file in repo_state.files:
            # Criteria: high LOC + many classes + high complexity
            if (file.lines > 400 and 
                len(file.classes) > 5 and 
                file.complexity_score > 60):
                
                god_modules.append({
                    "path": file.path,
                    "lines": file.lines,
                    "classes": len(file.classes),
                    "complexity": file.complexity_score,
                    "suggestion": f"Split {Path(file.path).stem} into multiple focused modules",
                })
        
        return sorted(god_modules, key=lambda x: x["lines"], reverse=True)
    
    @staticmethod
    def analyze_import_patterns(repo_state) -> Dict[str, Any]:
        """
        Analyze import patterns and identify issues.
        """
        
        import_frequency = defaultdict(int)
        circular_like = []
        
        for file in repo_state.files:
            for import_name in file.imports:
                import_frequency[import_name] += 1
        
        # Find most imported modules
        top_imports = sorted(import_frequency.items(), 
                            key=lambda x: x[1], 
                            reverse=True)[:10]
        
        return {
            "most_imported": top_imports,
            "import_diversity": len(import_frequency),
            "total_imports": sum(import_frequency.values()),
        }
    
    @staticmethod
    def suggest_modularization(repo_state) -> List[str]:
        """
        Suggest file/module splits based on analysis.
        """
        
        suggestions = []
        
        # Large files
        large_files = [f for f in repo_state.files if f.lines > 400]
        if large_files:
            suggestions.append(f"Split {len(large_files)} large files (>400 LOC) into smaller modules")
        
        # Complex files
        complex_files = [f for f in repo_state.files if f.complexity_score > 70]
        if complex_files:
            suggestions.append(f"Refactor {len(complex_files)} complex files (score >70) for better readability")
        
        # Many responsibilities
        god_modules = [f for f in repo_state.files 
                      if len(f.classes) > 5 and len(f.functions) > 15]
        if god_modules:
            suggestions.append(f"Extract responsibilities from {len(god_modules)} god modules")
        
        return suggestions


class TestCoverageEstimator:
    """Estimate test coverage needs."""
    
    @staticmethod
    def estimate_coverage_gaps(repo_state) -> Dict[str, Any]:
        """
        Estimate which files need more test coverage.
        """
        
        gaps = []
        
        for file in repo_state.files:
            # High-risk files: high complexity + many functions
            risk_score = (file.complexity_score * 0.6) + (len(file.functions) * 2)
            
            if risk_score > 50:
                gaps.append({
                    "file": file.path,
                    "risk_score": risk_score,
                    "complexity": file.complexity_score,
                    "functions": len(file.functions),
                    "suggested_coverage": min(95, 70 + (risk_score / 20)),
                })
        
        return {
            "high_risk_files": sorted(gaps, key=lambda x: x["risk_score"], reverse=True),
            "total_at_risk": len(gaps),
        }


class VisualizationHelper:
    """Generate visualization data and formats."""
    
    @staticmethod
    def generate_complexity_heatmap(repo_state) -> List[Dict[str, Any]]:
        """
        Generate heatmap data for complexity visualization.
        """
        
        # Group files by directory
        dir_groups = defaultdict(list)
        
        for file in repo_state.files:
            dir_name = Path(file.path).parent.name or "root"
            dir_groups[dir_name].append({
                "path": file.path,
                "complexity": file.complexity_score,
                "lines": file.lines,
            })
        
        # Calculate directory-level metrics
        heatmap = []
        for dir_name, files in dir_groups.items():
            avg_complexity = statistics.mean(f["complexity"] for f in files)
            max_complexity = max(f["complexity"] for f in files)
            total_lines = sum(f["lines"] for f in files)
            
            heatmap.append({
                "directory": dir_name,
                "file_count": len(files),
                "avg_complexity": round(avg_complexity, 1),
                "max_complexity": max_complexity,
                "total_lines": total_lines,
                "color_intensity": min(100, avg_complexity * 1.5),  # For visualization
            })
        
        return sorted(heatmap, key=lambda x: x["avg_complexity"], reverse=True)
    
    @staticmethod
    def generate_dependency_graph_viz(graph) -> str:
        """
        Generate Graphviz DOT format for dependency graph.
        """
        
        dot_lines = ["digraph CodeDependencies {"]
        dot_lines.append("  rankdir=LR;")
        dot_lines.append("  node [shape=box, style=rounded];")
        
        # Add nodes with complexity coloring
        for node, data in graph.nodes(data=True):
            complexity = data.get("complexity", 0)
            # Color based on complexity (red = high)
            if complexity > 70:
                color = "ff0000"
            elif complexity > 40:
                color = "ffaa00"
            else:
                color = "00aa00"
            
            label = Path(node).name
            dot_lines.append(f'  "{node}" [label="{label}", color="#{color}"];')
        
        # Add edges
        for src, dst in graph.edges():
            dot_lines.append(f'  "{src}" -> "{dst}";')
        
        dot_lines.append("}")
        
        return "\n".join(dot_lines)


# Example usage
if __name__ == "__main__":
    from backend.main import RepoIntelligence, KnowledgeGraph
    
    # Example: analyze a Python file
    test_code = """
    class DataProcessor:
        def __init__(self):
            self.data = []
        
        def process(self, item):
            if item:
                for x in self.data:
                    if x == item:
                        return True
            return False
    """
    
    analysis = RepoIntelligence.analyze_python_file("example.py", test_code)
    print(f"Complexity: {analysis['complexity_score']}")
    print(f"Functions: {len(analysis['functions'])}")
    print(f"Classes: {len(analysis['classes'])}")
