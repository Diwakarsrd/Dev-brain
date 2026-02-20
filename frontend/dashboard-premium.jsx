import React, { useState, useRef, useEffect } from 'react';
import {
  ChevronDown, Settings, Bell, User, Search, Send, Copy,
  Folder, File, AlertCircle, TrendingUp, Zap, Archive,
  CheckCircle2, AlertTriangle, Code2, GitBranch, MoreVertical,
  RefreshCw, Layout, Cpu, Gauge, BookOpen
} from 'lucide-react';

const DevBrainDashboard = () => {
  const [selectedFile, setSelectedFile] = useState('auth.middleware.ts');
  const [architectMode, setArchitectMode] = useState(true);
  const [chatMessages, setChatMessages] = useState([
    {
      id: 1,
      type: 'ai',
      message: "I've completed indexing the repository. I've noticed a new auth.middleware.ts file in the core directory. Would you like me to explain the new JWT verification logic or check for potential security vulnerabilities?",
      timestamp: '10:24 AM',
      context: ['auth.middleware.ts', 'validators.ts']
    }
  ]);
  const [input, setInput] = useState('');
  const [activeTab, setActiveTab] = useState('explorer'); // explorer, architect, graph, config
  const chatEndRef = useRef(null);

  useEffect(() => {
    chatEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, [chatMessages]);

  const handleSendMessage = () => {
    if (!input.trim()) return;

    const newUserMessage = {
      id: chatMessages.length + 1,
      type: 'user',
      message: input,
      timestamp: new Date().toLocaleTimeString('en-US', { hour: 'numeric', minute: '2-digit' })
    };

    setChatMessages([...chatMessages, newUserMessage]);

    setTimeout(() => {
      const aiResponse = {
        id: chatMessages.length + 2,
        type: 'ai',
        message: input.includes('authentication')
          ? 'The authentication flow uses a multi-layered middleware approach. Here\'s the core logic from src/auth/validate.ts:\n\nexport const validateToken = async (token: string) => {\n  const payload = jwt.verify(token, process.env.SECRET)\n  return await db.users.findById(payload.userId)\n}'
          : 'I\'ll analyze that for you.',
        timestamp: new Date().toLocaleTimeString('en-US', { hour: 'numeric', minute: '2-digit' }),
        context: ['src/auth/validate.ts', 'src/models/user.ts']
      };
      setChatMessages(prev => [...prev, aiResponse]);
    }, 600);

    setInput('');
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-950 via-slate-900 to-slate-950 text-white">
      {/* Header */}
      <header className="border-b border-slate-800/50 sticky top-0 z-40 backdrop-blur-xl bg-slate-950/40">
        <div className="flex items-center justify-between px-6 py-4">
          <div className="flex items-center gap-4 flex-1">
            <div className="flex items-center gap-2">
              <div className="w-8 h-8 rounded-lg bg-gradient-to-br from-blue-500 to-cyan-500 flex items-center justify-center">
                <Code2 className="w-5 h-5" />
              </div>
              <span className="font-bold">ARCHITECT V2</span>
            </div>

            <div className="flex-1 ml-8">
              <div className="flex items-center gap-2 max-w-xs">
                <GitBranch className="w-4 h-4 text-slate-400" />
                <select className="bg-slate-800/50 border border-slate-700 rounded px-3 py-1.5 text-sm flex-1 focus:outline-none focus:border-blue-500">
                  <option>my-awesome-repo</option>
                  <option>main branch</option>
                </select>
                <ChevronDown className="w-4 h-4 text-slate-400" />
              </div>
            </div>
          </div>

          <div className="flex items-center gap-4">
            <div className="flex items-center gap-2 px-3 py-1.5 bg-slate-800/50 border border-blue-500/30 rounded-lg">
              <div className="w-2 h-2 rounded-full bg-green-500 animate-pulse"></div>
              <span className="text-sm">ARCHITECT MODE: ACTIVE</span>
            </div>
            <button className="p-2 hover:bg-slate-800 rounded-lg transition">
              <Settings className="w-5 h-5" />
            </button>
            <button className="p-2 hover:bg-slate-800 rounded-lg transition relative">
              <Bell className="w-5 h-5" />
              <span className="absolute top-1 right-1 w-2 h-2 bg-red-500 rounded-full"></span>
            </button>
            <button className="w-8 h-8 rounded-full bg-gradient-to-br from-orange-400 to-red-400 flex items-center justify-center text-xs font-bold">
              JD
            </button>
          </div>
        </div>

        {/* Tabs */}
        <div className="flex border-t border-slate-800/50 px-6">
          {[
            { id: 'explorer', label: 'EXPLORER', icon: Folder },
            { id: 'architect', label: 'ARCHITECT', icon: Cpu },
            { id: 'graph', label: 'GRAPH', icon: GitBranch },
            { id: 'config', label: 'CONFIG', icon: Settings }
          ].map(tab => {
            const Icon = tab.icon;
            return (
              <button
                key={tab.id}
                onClick={() => setActiveTab(tab.id)}
                className={`flex items-center gap-2 px-4 py-3 border-b-2 text-sm font-medium transition-all ${
                  activeTab === tab.id
                    ? 'border-blue-500 text-blue-400'
                    : 'border-transparent text-slate-400 hover:text-slate-300'
                }`}
              >
                <Icon className="w-4 h-4" />
                {tab.label}
              </button>
            );
          })}
        </div>
      </header>

      <div className="flex h-[calc(100vh-120px)]">
        {/* Left Sidebar - Explorer */}
        <div className="w-80 border-r border-slate-800/50 overflow-y-auto bg-slate-950/20">
          {activeTab === 'explorer' && (
            <div className="p-4 space-y-4">
              {/* Architect Mode Toggle */}
              <div className="bg-slate-800/30 border border-blue-500/20 rounded-2xl p-4 hover:border-blue-500/40 transition cursor-pointer">
                <div className="flex items-center justify-between">
                  <div>
                    <div className="font-bold text-sm">Architect Mode</div>
                    <div className="text-xs text-slate-400 mt-1">AI-powered code insights active</div>
                  </div>
                  <button
                    onClick={() => setArchitectMode(!architectMode)}
                    className={`w-12 h-6 rounded-full transition-all ${
                      architectMode ? 'bg-blue-600' : 'bg-slate-700'
                    }`}
                  >
                    <div className={`w-5 h-5 rounded-full bg-white transition-transform ${
                      architectMode ? 'translate-x-6' : 'translate-x-0.5'
                    }`}></div>
                  </button>
                </div>
              </div>

              {/* Metrics */}
              <div className="space-y-2">
                <div className="text-xs font-bold text-slate-400 uppercase">Metrics</div>
                <div className="bg-slate-800/30 border border-slate-700/50 rounded-lg p-3">
                  <div className="text-2xl font-bold">42.84</div>
                  <div className="text-xs text-slate-400">Complexity Score</div>
                </div>
                <div className="bg-slate-800/30 border border-slate-700/50 rounded-lg p-3">
                  <div className="text-2xl font-bold">12</div>
                  <div className="text-xs text-slate-400">Dead Code Functions</div>
                </div>
              </div>

              {/* File Explorer */}
              <div>
                <div className="flex items-center justify-between mb-3">
                  <div className="text-xs font-bold text-slate-400 uppercase">File Explorer</div>
                  <button className="text-blue-400 text-xs font-bold hover:text-blue-300">Refactor All</button>
                </div>

                <div className="space-y-1">
                  <div className="flex items-center gap-2 px-3 py-2 hover:bg-slate-800/50 rounded-lg cursor-pointer">
                    <ChevronDown className="w-4 h-4 text-slate-400" />
                    <Folder className="w-4 h-4 text-blue-400" />
                    <span>src/components</span>
                    <span className="ml-auto text-xs bg-slate-800 px-2 py-0.5 rounded text-slate-300">12</span>
                  </div>

                  {['AuthHandler.tsx', 'Navigation.tsx', 'DataLayers.ts'].map((file, i) => {
                    const statuses = ['HIGH DEBT', 'HEALTHY', 'MEDIUM'];
                    const colors = ['text-red-500', 'text-green-500', 'text-amber-500'];

                    return (
                      <div
                        key={i}
                        onClick={() => setSelectedFile(file)}
                        className={`flex items-center gap-2 px-6 py-2.5 rounded-lg cursor-pointer transition-all ml-2 ${
                          selectedFile === file
                            ? 'bg-blue-500/20 border border-blue-500/50'
                            : 'hover:bg-slate-800/30'
                        }`}
                      >
                        <File className="w-3.5 h-3.5 text-slate-400" />
                        <span className="text-sm flex-1">{file}</span>
                        <div className={`w-1 h-4 rounded-full ${i === 0 ? 'bg-red-500' : i === 1 ? 'bg-green-500' : 'bg-amber-500'}`}></div>
                      </div>
                    );
                  })}
                </div>
              </div>

              {/* Issues */}
              <div>
                <div className="text-xs font-bold text-slate-400 uppercase mb-3 flex items-center gap-2">
                  <AlertTriangle className="w-4 h-4 text-red-500" />
                  3 Hotspots Detected
                </div>
                <div className="h-2 bg-slate-800 rounded-full overflow-hidden">
                  <div className="h-full bg-gradient-to-r from-red-500 to-orange-500 w-1/3"></div>
                </div>
              </div>
            </div>
          )}

          {activeTab === 'architect' && (
            <div className="p-4">
              <div className="text-sm text-slate-400">Architecture insights loading...</div>
            </div>
          )}
        </div>

        {/* Main Content */}
        <div className="flex-1 flex flex-col">
          {/* Content Area */}
          <div className="flex-1 overflow-hidden flex">
            {/* Center - Code/Info */}
            <div className="flex-1 border-r border-slate-800/50 overflow-y-auto">
              {activeTab === 'explorer' && (
                <div className="p-6">
                  <div className="mb-6">
                    <h2 className="text-2xl font-bold mb-4">File: {selectedFile}</h2>
                    <div className="space-y-4">
                      <div className="bg-slate-800/30 border border-slate-700/50 rounded-xl p-4">
                        <div className="text-xs font-bold text-slate-400 mb-2">Quick Actions</div>
                        <div className="flex gap-2">
                          <button className="flex-1 px-3 py-2.5 bg-slate-700/50 hover:bg-slate-700 rounded-lg text-sm font-medium transition">
                            Explain this function
                          </button>
                          <button className="flex-1 px-3 py-2.5 bg-slate-700/50 hover:bg-slate-700 rounded-lg text-sm font-medium transition">
                            Refactor for performance
                          </button>
                          <button className="flex-1 px-3 py-2.5 bg-slate-700/50 hover:bg-slate-700 rounded-lg text-sm font-medium transition">
                            Find unused code
                          </button>
                        </div>
                      </div>

                      <div className="bg-slate-800/50 border border-slate-700/50 rounded-xl p-4 font-mono text-sm">
                        <div className="text-slate-400">// JWT Verification Middleware</div>
                        <div className="text-purple-400">export const</div>
                        <div><span className="text-purple-400">validateToken</span> = <span className="text-yellow-400">async</span> (<span className="text-slate-300">token</span>) => {'{'}</div>
                        <div className="ml-4"><span className="text-purple-400">const</span> token = req.headers[<span className="text-green-400">'auth'</span>]</div>
                        <div className="ml-4"><span className="text-purple-400">if</span> (!token) <span className="text-purple-400">return</span> res.status(<span className="text-orange-400">401</span>)</div>
                        <div>{'}'}</div>
                      </div>
                    </div>
                  </div>
                </div>
              )}
            </div>

            {/* Right Sidebar - Chat */}
            <div className="w-96 border-l border-slate-800/50 bg-slate-950/40 flex flex-col">
              {/* Chat Header */}
              <div className="border-b border-slate-800/50 p-4">
                <h3 className="font-bold">Ask Architect</h3>
                <p className="text-xs text-slate-400 mt-1">AI-powered code insights</p>
              </div>

              {/* Messages */}
              <div className="flex-1 overflow-y-auto p-4 space-y-4">
                {chatMessages.map((msg) => (
                  <div key={msg.id} className={`flex ${msg.type === 'user' ? 'justify-end' : 'justify-start'}`}>
                    <div className={`max-w-xs ${msg.type === 'user' ? 'order-2' : 'order-1'}`}>
                      <div className={`rounded-2xl px-4 py-3 ${
                        msg.type === 'user'
                          ? 'bg-blue-600/80 text-white'
                          : 'bg-slate-800/50 border border-slate-700 text-slate-100'
                      }`}>
                        <p className="text-sm leading-relaxed">{msg.message}</p>

                        {msg.type === 'ai' && msg.context && (
                          <div className="mt-3 pt-3 border-t border-slate-700/50">
                            <div className="text-xs text-slate-400 mb-2">Context: {msg.context.length} files referenced</div>
                            <button className="text-xs text-blue-400 hover:text-blue-300 font-medium">
                              VIEW CONTEXT →
                            </button>
                          </div>
                        )}
                      </div>
                      <div className="text-xs text-slate-500 mt-1 px-1">{msg.timestamp}</div>
                    </div>
                  </div>
                ))}
                <div ref={chatEndRef} />
              </div>

              {/* Input */}
              <div className="border-t border-slate-800/50 p-4 space-y-3">
                <div className="flex gap-2">
                  <input
                    type="text"
                    value={input}
                    onChange={(e) => setInput(e.target.value)}
                    onKeyPress={(e) => e.key === 'Enter' && handleSendMessage()}
                    placeholder="Ask Architect anything..."
                    className="flex-1 bg-slate-800/50 border border-slate-700 rounded-xl px-4 py-3 text-sm focus:outline-none focus:border-blue-500 transition"
                  />
                  <button
                    onClick={handleSendMessage}
                    className="w-10 h-10 rounded-xl bg-blue-600 hover:bg-blue-700 flex items-center justify-center transition"
                  >
                    <Send className="w-4 h-4" />
                  </button>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

export default DevBrainDashboard;
