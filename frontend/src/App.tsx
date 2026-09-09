import React, { useEffect, useState } from 'react'
import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom'
import { useAppStore } from './store/appStore'
import { frivenAPI } from './services/frivenAPI'

// Pages - lazy loaded
const Landing = React.lazy(() => import('./pages/Landing'))
const Dashboard = React.lazy(() => import('./pages/Dashboard'))
const EligibilityWizard = React.lazy(() => import('./pages/EligibilityWizard'))
const Results = React.lazy(() => import('./pages/Results'))
const BestBenefit = React.lazy(() => import('./pages/BestBenefit'))
const Documents = React.lazy(() => import('./pages/Documents'))
const SchemeExplorer = React.lazy(() => import('./pages/SchemeExplorer'))

// Components
import AppShell from './components/AppShell'
import FrivenPanel from './components/FrivenPanel'

import './App.css'

// Loading component
const PageLoader = () => (
  <div className="flex items-center justify-center min-h-screen">
    <div className="h-8 w-8 border-4 border-indigo-500 border-t-transparent rounded-full animate-spin"></div>
  </div>
)

export default function App() {
  const { setSessionId, sessionId } = useAppStore()
  const [backendOnline, setBackendOnline] = useState<boolean | null>(null)
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const initialize = async () => {
      try {
        const health = await frivenAPI.healthCheck()
        setBackendOnline(health.status === 'ok')

        if (!sessionId) {
          const session = await frivenAPI.createSession()
          setSessionId(session.session_id)
        }
      } catch (error) {
        console.error('Initialization error:', error)
        setBackendOnline(false)
      } finally {
        setLoading(false)
      }
    }

    initialize()
  }, [setSessionId, sessionId])

  if (loading) {
    return (
      <div className="flex items-center justify-center min-h-screen bg-gradient-to-br from-slate-900 to-slate-800">
        <div className="text-center">
          <div className="mb-4 inline-block">
            <div className="h-12 w-12 border-4 border-indigo-500 border-t-transparent rounded-full animate-spin"></div>
          </div>
          <h2 className="text-xl font-semibold text-white mb-2">Loading ScholarWise TN</h2>
          <p className="text-slate-400">Initializing...</p>
        </div>
      </div>
    )
  }

  if (backendOnline === false) {
    return (
      <div className="flex items-center justify-center min-h-screen bg-slate-50">
        <div className="text-center max-w-md p-6">
          <div className="mb-4 text-5xl">⚠️</div>
          <h2 className="text-2xl font-bold text-slate-900 mb-2">Backend Offline</h2>
          <p className="text-slate-600 mb-4">
            Start the backend first:
          </p>
          <code className="block bg-slate-100 p-3 rounded text-sm text-slate-800 mb-6 font-mono">
            python main.py
          </code>
          <button
            onClick={() => window.location.reload()}
            className="px-6 py-2 bg-indigo-600 text-white rounded-lg hover:bg-indigo-700 transition"
          >
            Retry
          </button>
        </div>
      </div>
    )
  }

  return (
    <Router>
      <AppShell>
        <div className="flex h-screen bg-slate-50">
          <div className="flex-1 overflow-y-auto">
            <React.Suspense fallback={<PageLoader />}>
              <Routes>
                <Route path="/" element={<Landing />} />
                <Route path="/dashboard" element={<Dashboard />} />
                <Route path="/eligibility" element={<EligibilityWizard />} />
                <Route path="/results" element={<Results />} />
                <Route path="/best-benefit" element={<BestBenefit />} />
                <Route path="/documents" element={<Documents />} />
                <Route path="/schemes" element={<SchemeExplorer />} />
                <Route path="*" element={<Navigate to="/" replace />} />
              </Routes>
            </React.Suspense>
          </div>

          {sessionId && <FrivenPanel />}
        </div>
      </AppShell>
    </Router>
  )
}
