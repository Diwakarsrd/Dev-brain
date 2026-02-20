import React, { useState, useEffect } from 'react';
import { ArrowRight, Github, Zap, Code2, GitBranch, Check, ChevronDown } from 'lucide-react';

const DevBrainLanding = () => {
  const [isScrolled, setIsScrolled] = useState(false);

  useEffect(() => {
    const handleScroll = () => setIsScrolled(window.scrollY > 10);
    window.addEventListener('scroll', handleScroll);
    return () => window.removeEventListener('scroll', handleScroll);
  }, []);

  return (
    <div className="min-h-screen bg-gradient-to-b from-slate-950 via-blue-950 to-slate-950 text-white overflow-hidden">
      {/* Navigation */}
      <nav className={`fixed top-0 w-full z-50 transition-all duration-300 ${
        isScrolled ? 'bg-slate-950/80 backdrop-blur-lg border-b border-blue-500/10' : ''
      }`}>
        <div className="max-w-6xl mx-auto px-6 py-4 flex items-center justify-between">
          <div className="flex items-center gap-3">
            <div className="w-10 h-10 rounded-lg bg-gradient-to-br from-blue-500 to-cyan-500 flex items-center justify-center">
              <Code2 className="w-6 h-6" />
            </div>
            <span className="text-xl font-bold">Dev Brain</span>
          </div>
          <div className="flex items-center gap-6">
            <a href="#" className="text-sm hover:text-blue-400 transition">Docs</a>
            <a href="#" className="text-sm hover:text-blue-400 transition">GitHub</a>
            <button className="px-6 py-2.5 rounded-lg bg-gradient-to-r from-blue-600 to-cyan-600 hover:from-blue-700 hover:to-cyan-700 font-medium transition-all shadow-lg hover:shadow-xl">
              Get Started
            </button>
          </div>
        </div>
      </nav>

      {/* Hero Section */}
      <section className="min-h-screen flex items-center justify-center pt-20 px-6">
        <div className="max-w-4xl mx-auto text-center">
          <div className="inline-block px-4 py-1.5 rounded-full border border-blue-500/30 bg-blue-500/10 mb-6 text-sm">
            <span className="text-blue-400">✨ NEW: v2.0 ARCHITECTURE MAPPING</span>
          </div>

          <h1 className="text-6xl md:text-7xl font-bold mb-6 leading-tight">
            Understand Any
            <br />
            <span className="bg-gradient-to-r from-blue-400 via-cyan-400 to-blue-500 bg-clip-text text-transparent">
              Codebase in 60
            </span>
            <br />
            Seconds
          </h1>

          <p className="text-xl text-slate-400 mb-8 max-w-2xl mx-auto leading-relaxed">
            Connect your repo and let Dev Brain map dependencies, logic flows, and technical debt. Built for elite engineering teams.
          </p>

          <div className="flex gap-4 justify-center mb-16">
            <button className="group px-8 py-4 rounded-lg bg-gradient-to-r from-blue-600 to-cyan-600 hover:from-blue-700 hover:to-cyan-700 font-semibold flex items-center gap-2 transition-all shadow-2xl hover:shadow-cyan-500/20">
              <GitBranch className="w-5 h-5" />
              Connect GitHub Repository
              <ArrowRight className="w-5 h-5 group-hover:translate-x-1 transition" />
            </button>
            <button className="px-8 py-4 rounded-lg border border-slate-700 hover:border-blue-500/50 font-semibold transition-all">
              No credit card required • GDPR compliant
            </button>
          </div>

          {/* Floating cards showing progress */}
          <div className="relative h-96 flex items-center justify-center">
            <div className="absolute inset-0 bg-gradient-to-r from-blue-500/10 via-transparent to-cyan-500/10 rounded-3xl blur-3xl"></div>
            <div className="relative grid grid-cols-3 gap-4 text-left text-sm">
              <div className="bg-slate-800/50 backdrop-blur border border-blue-500/20 rounded-2xl p-4 hover:border-blue-500/50 transition">
                <div className="text-blue-400 font-bold text-lg mb-1">🔄 Indexing</div>
                <div className="text-slate-400">Analyzing repository...</div>
              </div>
              <div className="bg-slate-800/50 backdrop-blur border border-blue-500/20 rounded-2xl p-4 hover:border-blue-500/50 transition">
                <div className="text-blue-400 font-bold text-lg mb-1">🧠 Embedding</div>
                <div className="text-slate-400">Understanding logic...</div>
              </div>
              <div className="bg-slate-800/50 backdrop-blur border border-blue-500/20 rounded-2xl p-4 hover:border-blue-500/50 transition">
                <div className="text-blue-400 font-bold text-lg mb-1">⚡ Intelligence</div>
                <div className="text-slate-400">Generating insights...</div>
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* Features Section */}
      <section className="py-20 px-6 border-t border-blue-500/10">
        <div className="max-w-6xl mx-auto">
          <h2 className="text-4xl font-bold text-center mb-16">Core Intelligence</h2>

          <div className="grid grid-cols-1 md:grid-cols-2 gap-8">
            {[
              {
                icon: <Zap className="w-6 h-6" />,
                title: 'Real-time Ingestion',
                desc: 'Continuous synchronization with your Git providers. We process changes as they happen, keeping your brain up to date.'
              },
              {
                icon: <Code2 className="w-6 h-6" />,
                title: 'Semantic Embedding',
                desc: 'Beyond keyword search. We understand the logic and intent behind your functions using state-of-the-art vector models.'
              },
              {
                icon: <GitBranch className="w-6 h-6" />,
                title: 'Graph Dependency',
                desc: 'Visualize how services, files, and functions connect. Instantly spot circular dependencies and dead code paths.'
              },
              {
                icon: <Zap className="w-6 h-6" />,
                title: 'Query Intelligence',
                desc: 'Ask natural language questions about your codebase. "Where do we handle authentication?" gets instant answers.'
              }
            ].map((feature, i) => (
              <div key={i} className="bg-slate-800/30 backdrop-blur border border-blue-500/10 rounded-2xl p-8 hover:border-blue-500/30 transition-all group">
                <div className="w-12 h-12 rounded-xl bg-gradient-to-br from-blue-500/20 to-cyan-500/20 flex items-center justify-center text-blue-400 mb-4 group-hover:from-blue-500/40 group-hover:to-cyan-500/40 transition">
                  {feature.icon}
                </div>
                <h3 className="text-xl font-bold mb-3">{feature.title}</h3>
                <p className="text-slate-400">{feature.desc}</p>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* Stats */}
      <section className="py-20 px-6 border-t border-blue-500/10">
        <div className="max-w-6xl mx-auto grid grid-cols-3 gap-8 text-center">
          <div>
            <div className="text-4xl font-bold text-blue-400 mb-2">2,000+</div>
            <div className="text-slate-400">Developers</div>
          </div>
          <div>
            <div className="text-4xl font-bold text-blue-400 mb-2">60s</div>
            <div className="text-slate-400">Analysis Time</div>
          </div>
          <div>
            <div className="text-4xl font-bold text-blue-400 mb-2">99.9%</div>
            <div className="text-slate-400">Uptime</div>
          </div>
        </div>
      </section>

      {/* CTA */}
      <section className="py-20 px-6 border-t border-blue-500/10">
        <div className="max-w-3xl mx-auto text-center">
          <h2 className="text-4xl font-bold mb-6">Ready to decode your legacy?</h2>
          <button className="px-8 py-4 rounded-lg bg-gradient-to-r from-blue-600 to-cyan-600 hover:from-blue-700 hover:to-cyan-700 font-semibold flex items-center gap-2 mx-auto transition-all shadow-2xl hover:shadow-cyan-500/20">
            <ArrowRight className="w-5 h-5" />
            Launch Dev Brain Free
          </button>
          <p className="text-slate-500 text-sm mt-4">Join 2,000+ engineers building smarter</p>
        </div>
      </section>

      {/* Footer */}
      <footer className="border-t border-blue-500/10 py-12 px-6 bg-slate-950/50">
        <div className="max-w-6xl mx-auto grid grid-cols-4 gap-8 mb-8">
          <div>
            <h4 className="font-bold mb-4">Product</h4>
            <ul className="space-y-2 text-sm text-slate-400">
              <li><a href="#" className="hover:text-blue-400">Features</a></li>
              <li><a href="#" className="hover:text-blue-400">Pricing</a></li>
              <li><a href="#" className="hover:text-blue-400">Security</a></li>
            </ul>
          </div>
          <div>
            <h4 className="font-bold mb-4">Company</h4>
            <ul className="space-y-2 text-sm text-slate-400">
              <li><a href="#" className="hover:text-blue-400">About</a></li>
              <li><a href="#" className="hover:text-blue-400">Blog</a></li>
              <li><a href="#" className="hover:text-blue-400">Careers</a></li>
            </ul>
          </div>
          <div>
            <h4 className="font-bold mb-4">Legal</h4>
            <ul className="space-y-2 text-sm text-slate-400">
              <li><a href="#" className="hover:text-blue-400">Privacy</a></li>
              <li><a href="#" className="hover:text-blue-400">Terms</a></li>
              <li><a href="#" className="hover:text-blue-400">Changelog</a></li>
            </ul>
          </div>
          <div>
            <h4 className="font-bold mb-4">Follow</h4>
            <ul className="space-y-2 text-sm text-slate-400">
              <li><a href="#" className="hover:text-blue-400">Twitter</a></li>
              <li><a href="#" className="hover:text-blue-400">GitHub</a></li>
              <li><a href="#" className="hover:text-blue-400">Discord</a></li>
            </ul>
          </div>
        </div>
        <div className="border-t border-blue-500/10 pt-8 text-center text-sm text-slate-500">
          BUILT FOR DEVELOPERS BY DEVELOPERS
        </div>
      </footer>
    </div>
  );
};

export default DevBrainLanding;
