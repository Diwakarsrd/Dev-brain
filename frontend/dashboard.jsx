import React, { useState, useEffect } from 'react';
import { Code2, GitBranch, Activity, Zap, TrendingUp, AlertCircle, CheckCircle, Lock, Layers } from 'lucide-react';

const DevBrainDashboard = () => {
  const [activeRepo, setActiveRepo] = useState(null);
  const [chatMessages, setChatMessages] = useState([]);
  const [inputValue, setInputValue] = useState('');
  const [selectedFile, setSelectedFile] = useState(null);
  const [metrics, setMetrics] = useState(null);
  const [loading, setLoading] = useState(false);
  const [graphData, setGraphData] = useState(null);
  const [analysisResults, setAnalysisResults] = useState(null);

  // Mock data for demo
  useEffect(() => {
    setMetrics({
      totalFiles: 156,
      totalLines: 42890,
      avgComplexity: 34.5,
      circularDeps: 3,
      codeSmells: 12,
      coverage: 67,
      deadCode: 8
    });
  }, []);

  const handleChat = async () => {
    if (!inputValue.trim()) return;

    // Add user message
    const newMessage = { role: 'user', content: inputValue };
    setChatMessages([...chatMessages, newMessage]);
    setInputValue('');
    setLoading(true);

    // Simulate API call
    await new Promise(resolve => setTimeout(resolve, 1000));

    const response = {
      role: 'assistant',
      content: 'I analyzed your codebase architecture. Here are the key findings:\n\n1. **Tight Coupling Detected**: The auth module has 7 hard dependencies on service utils.\n2. **Dead Code**: 3 utility functions are never called.\n3. **Refactoring Priority**: Split large files in src/components - 4 files exceed 400 LOC.\n\nWould you like me to suggest specific refactorings?'
    };

    setChatMessages([...chatMessages, newMessage, response]);
    setLoading(false);
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-900 via-slate-800 to-slate-900 text-white font-sans">
      {/* Header */}
      <header className="border-b border-slate-700/50 backdrop-blur-xl bg-slate-900/70 sticky top-0 z-40">
        <div className="max-w-7xl mx-auto px-6 py-4 flex items-center justify-between">
          <div className="flex items-center gap-3">
            <div className="bg-gradient-to-br from-emerald-400 to-cyan-400 p-2.5 rounded-lg">
              <Code2 className="w-6 h-6 text-slate-900" />
            </div>
            <div>
              <h1 className="text-xl font-bold tracking-tight">Dev Brain</h1>
              <p className="text-xs text-slate-400">Architect-Level Code Intelligence</p>
            </div>
          </div>
          
          <div className="hidden md:flex items-center gap-6">
            <button className="flex items-center gap-2 px-4 py-2 rounded-lg text-sm font-medium hover:bg-slate-700 transition-colors">
              <GitBranch className="w-4 h-4" />
              Upload Repo
            </button>
            <div className="w-10 h-10 rounded-lg bg-gradient-to-br from-emerald-400 to-cyan-400 flex items-center justify-center">
              <span className="text-slate-900 font-bold text-sm">JD</span>
            </div>
          </div>
        </div>
      </header>

      {/* Main Layout */}
      <div className="grid grid-cols-1 lg:grid-cols-4 gap-6 p-6 max-w-7xl mx-auto">
        
        {/* Left Sidebar - Navigation */}
        <div className="lg:col-span-1 space-y-6">
          {/* Repo Selector */}
          <div className="rounded-xl border border-slate-700/50 bg-slate-800/30 backdrop-blur p-4">
            <h3 className="text-sm font-semibold mb-4 text-slate-300">Repositories</h3>
            <div className="space-y-2">
              {['nextjs-app', 'fastapi-backend', 'python-lib'].map((repo, i) => (
                <button
                  key={i}
                  onClick={() => setActiveRepo(repo)}
                  className={`w-full text-left px-3 py-2.5 rounded-lg text-sm transition-all ${
                    activeRepo === repo
                      ? 'bg-emerald-500/20 border border-emerald-500/50 text-emerald-400'
                      : 'hover:bg-slate-700/30 text-slate-300'
                  }`}
                >
                  <div className="flex items-center gap-2">
                    <GitBranch className="w-4 h-4 opacity-60" />
                    <span className="font-medium">{repo}</span>
                  </div>
                </button>
              ))}
            </div>
          </div>

          {/* File Tree */}
          <div className="rounded-xl border border-slate-700/50 bg-slate-800/30 backdrop-blur p-4 max-h-96 overflow-y-auto">
            <h3 className="text-sm font-semibold mb-3 text-slate-300">Project Structure</h3>
            <div className="space-y-1 text-xs">
              {['src/', 'src/components/', 'src/utils/', 'src/api/', 'tests/', 'public/'].map((path, i) => (
                <div key={i} className="flex items-center gap-2 py-1.5 px-2 hover:bg-slate-700/20 rounded cursor-pointer text-slate-400">
                  <Layers className="w-3.5 h-3.5 opacity-50" />
                  {path}
                </div>
              ))}
            </div>
          </div>

          {/* Metrics Panel */}
          {metrics && (
            <div className="rounded-xl border border-slate-700/50 bg-slate-800/30 backdrop-blur p-4 space-y-3">
              <h3 className="text-sm font-semibold text-slate-300 mb-4">Key Metrics</h3>
              
              <div className="space-y-2">
                <MetricBadge 
                  icon={<TrendingUp className="w-4 h-4" />}
                  label="Files"
                  value={metrics.totalFiles}
                  unit=""
                />
                <MetricBadge 
                  icon={<Activity className="w-4 h-4" />}
                  label="Avg Complexity"
                  value={Math.round(metrics.avgComplexity)}
                  unit="/100"
                  alert={metrics.avgComplexity > 40}
                />
                <MetricBadge 
                  icon={<AlertCircle className="w-4 h-4" />}
                  label="Code Smells"
                  value={metrics.codeSmells}
                  unit={`/${metrics.totalFiles}`}
                  alert={metrics.codeSmells > 5}
                />
              </div>
            </div>
          )}
        </div>

        {/* Center - Main Content */}
        <div className="lg:col-span-2 space-y-6">
          {/* Insights Cards */}
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            <InsightCard
              icon={<Lock className="w-5 h-5" />}
              title="Circular Dependencies"
              value="3 Found"
              description="auth → services → utils → auth"
              severity="warning"
            />
            <InsightCard
              icon={<Zap className="w-5 h-5" />}
              title="Refactoring Priority"
              value="High"
              description="4 files exceed 400 LOC"
              severity="critical"
            />
            <InsightCard
              icon={<CheckCircle className="w-5 h-5" />}
              title="Dead Code"
              value="8 Items"
              description="Functions never called"
              severity="info"
            />
            <InsightCard
              icon={<TrendingUp className="w-5 h-5" />}
              title="Test Coverage"
              value="67%"
              description="Target: 80%"
              severity="warning"
            />
          </div>

          {/* Architecture Graph */}
          <div className="rounded-xl border border-slate-700/50 bg-slate-800/30 backdrop-blur p-6">
            <h3 className="text-sm font-semibold text-slate-300 mb-4">System Architecture</h3>
            <div className="aspect-video rounded-lg bg-slate-900/50 border border-slate-700/30 flex items-center justify-center">
              <div className="text-center">
                <div className="mb-4 opacity-50">
                  <Layers className="w-12 h-12 mx-auto" />
                </div>
                <p className="text-sm text-slate-400">Interactive architecture graph</p>
                <p className="text-xs text-slate-500 mt-1">156 nodes • 342 edges</p>
              </div>
            </div>
          </div>
        </div>

        {/* Right Sidebar - Chat & Context */}
        <div className="lg:col-span-1">
          <div className="rounded-xl border border-slate-700/50 bg-slate-800/30 backdrop-blur p-4 h-full flex flex-col">
            <h3 className="text-sm font-semibold mb-4 text-slate-300">Architecture Assistant</h3>
            
            {/* Chat Messages */}
            <div className="flex-1 space-y-3 mb-4 overflow-y-auto max-h-64">
              {chatMessages.length === 0 ? (
                <div className="flex items-center justify-center h-32 text-center">
                  <p className="text-xs text-slate-500">Ask about architecture, code quality, or refactoring.</p>
                </div>
              ) : (
                chatMessages.map((msg, i) => (
                  <div
                    key={i}
                    className={`p-2.5 rounded-lg text-xs leading-relaxed ${
                      msg.role === 'user'
                        ? 'bg-emerald-500/20 text-emerald-200 border border-emerald-500/30'
                        : 'bg-slate-700/30 text-slate-300'
                    }`}
                  >
                    {msg.content}
                  </div>
                ))
              )}
              {loading && (
                <div className="p-2.5 rounded-lg bg-slate-700/30 text-slate-400 text-xs animate-pulse">
                  Analyzing your codebase...
                </div>
              )}
            </div>

            {/* Input */}
            <div className="space-y-2">
              <input
                type="text"
                value={inputValue}
                onChange={(e) => setInputValue(e.target.value)}
                onKeyPress={(e) => e.key === 'Enter' && handleChat()}
                placeholder="Ask about architecture..."
                className="w-full px-3 py-2 rounded-lg bg-slate-700/40 border border-slate-600/50 text-xs text-white placeholder-slate-500 focus:outline-none focus:border-emerald-500/50 focus:bg-slate-700/60 transition-all"
              />
              <button
                onClick={handleChat}
                disabled={loading || !inputValue.trim()}
                className="w-full px-3 py-2 rounded-lg bg-emerald-500/20 hover:bg-emerald-500/30 border border-emerald-500/50 text-xs font-medium text-emerald-300 transition-all disabled:opacity-50 disabled:cursor-not-allowed"
              >
                Analyze
              </button>
            </div>
          </div>
        </div>
      </div>

      {/* Bottom Section - Quick Analysis */}
      <div className="border-t border-slate-700/50 bg-slate-800/20 backdrop-blur p-6 mt-8">
        <div className="max-w-7xl mx-auto">
          <h2 className="text-lg font-bold mb-4">Suggested Actions</h2>
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
            {[
              { label: 'Review Circular Deps', icon: <AlertCircle /> },
              { label: 'Extract Large Files', icon: <Layers /> },
              { label: 'Fix Code Smells', icon: <Zap /> },
              { label: 'Generate Docs', icon: <Code2 /> },
            ].map((action, i) => (
              <button
                key={i}
                className="flex items-center gap-3 p-4 rounded-lg border border-slate-700/50 hover:border-emerald-500/50 hover:bg-slate-700/20 transition-all group"
              >
                <div className="text-slate-400 group-hover:text-emerald-400 transition-colors">
                  {action.icon}
                </div>
                <span className="text-sm font-medium text-slate-300 group-hover:text-emerald-300">
                  {action.label}
                </span>
              </button>
            ))}
          </div>
        </div>
      </div>
    </div>
  );
};

// Components

const MetricBadge = ({ icon, label, value, unit, alert = false }) => (
  <div className="flex items-center justify-between p-2.5 rounded-lg bg-slate-700/20 border border-slate-600/30">
    <div className="flex items-center gap-2">
      <span className={alert ? 'text-amber-400' : 'text-slate-400'}>
        {icon}
      </span>
      <span className="text-xs text-slate-400">{label}</span>
    </div>
    <span className={`font-semibold text-sm ${alert ? 'text-amber-400' : 'text-slate-300'}`}>
      {value}{unit}
    </span>
  </div>
);

const InsightCard = ({ icon, title, value, description, severity = 'info' }) => {
  const severityStyles = {
    critical: 'border-red-500/30 bg-red-500/10',
    warning: 'border-amber-500/30 bg-amber-500/10',
    info: 'border-blue-500/30 bg-blue-500/10',
  };

  return (
    <div className={`rounded-lg border p-4 ${severityStyles[severity]} backdrop-blur`}>
      <div className="flex items-start justify-between mb-3">
        <span className={`p-2 rounded-lg ${
          severity === 'critical' ? 'bg-red-500/20 text-red-400' :
          severity === 'warning' ? 'bg-amber-500/20 text-amber-400' :
          'bg-blue-500/20 text-blue-400'
        }`}>
          {icon}
        </span>
      </div>
      <h4 className="text-sm font-semibold text-slate-200 mb-1">{title}</h4>
      <p className="text-2xl font-bold text-slate-100 mb-2">{value}</p>
      <p className="text-xs text-slate-400">{description}</p>
    </div>
  );
};

export default DevBrainDashboard;
