import React from 'react'
import { useNavigate, useLocation } from 'react-router-dom'
import { useAppStore } from '../store/appStore'

export default function Sidebar() {
  const navigate = useNavigate()
  const location = useLocation()
  const { demoMode, setDemoMode } = useAppStore()

  const menuItems = [
    { path: '/', label: '🏠 Home', icon: 'home' },
    { path: '/dashboard', label: '📊 Dashboard', icon: 'dashboard' },
    { path: '/eligibility', label: '✓ Eligibility Check', icon: 'check' },
    { path: '/results', label: '📋 Results', icon: 'results' },
    { path: '/best-benefit', label: '⭐ Best Benefit', icon: 'star' },
    { path: '/documents', label: '📄 Documents', icon: 'docs' },
    { path: '/schemes', label: '🎓 All Schemes', icon: 'schemes' },
  ]

  const isActive = (path: string) => location.pathname === path

  return (
    <aside className="w-64 bg-slate-900 text-white flex flex-col border-r border-slate-800">
      {/* Logo */}
      <div className="p-6 border-b border-slate-800">
        <div className="text-2xl font-bold">🎓 FRIYEN</div>
        <p className="text-xs text-slate-400 mt-1">Financial Rights Intelligence</p>
      </div>

      {/* Navigation */}
      <nav className="flex-1 px-4 py-6 space-y-2 overflow-y-auto">
        {menuItems.map(item => (
          <button
            key={item.path}
            onClick={() => navigate(item.path)}
            className={`w-full text-left px-4 py-3 rounded-lg transition font-medium ${
              isActive(item.path)
                ? 'bg-indigo-600 text-white'
                : 'text-slate-300 hover:bg-slate-800'
            }`}
          >
            {item.label}
          </button>
        ))}
      </nav>

      {/* Demo Mode Toggle */}
      <div className="p-4 border-t border-slate-800">
        <label className="flex items-center gap-3 cursor-pointer">
          <input
            type="checkbox"
            checked={demoMode}
            onChange={e => setDemoMode(e.target.checked)}
            className="w-4 h-4 rounded"
          />
          <span className="text-sm text-slate-300">Demo Mode</span>
        </label>
      </div>

      {/* Footer */}
      <div className="p-4 border-t border-slate-800 text-xs text-slate-400 text-center">
        <p>ScholarWise TN v1.0</p>
        <p>Powered by FRIYEN AI</p>
      </div>
    </aside>
  )
}
