import React from 'react'
import { useNavigate } from 'react-router-dom'
import { useAppStore } from '../store/appStore'

export default function Landing() {
  const navigate = useNavigate()
  const { setDemoMode } = useAppStore()

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-900 via-indigo-900 to-slate-900 text-white p-6">
      <div className="max-w-4xl mx-auto py-20">
        <div className="text-center">
          <div className="text-7xl mb-6">🎓</div>
          <h1 className="text-5xl font-bold mb-4">ScholarWise TN</h1>
          <p className="text-2xl text-indigo-100 mb-2">Your AI-Powered Scholarship Navigator</p>
          <p className="text-lg text-indigo-200 max-w-2xl mx-auto mb-12">
            Discover eligible scholarships, resolve conflicts, and optimize your scholarship package with FRIYEN
          </p>

          <div className="flex justify-center gap-4 mb-16">
            <button
              onClick={() => {
                setDemoMode(true)
                navigate('/dashboard')
              }}
              className="px-8 py-4 bg-indigo-600 hover:bg-indigo-700 rounded-lg font-semibold text-lg transition"
            >
              Try Demo Mode →
            </button>
            <button
              onClick={() => navigate('/eligibility')}
              className="px-8 py-4 bg-slate-700 hover:bg-slate-600 rounded-lg font-semibold text-lg transition"
            >
              Start Eligibility Check →
            </button>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mt-16">
            <div className="bg-white bg-opacity-10 backdrop-blur-md border border-white border-opacity-20 rounded-xl p-6">
              <div className="text-4xl mb-3">✨</div>
              <h3 className="text-xl font-bold mb-2">Smart Eligibility</h3>
              <p className="text-indigo-100">AI-powered evaluation against 38+ scholarship schemes</p>
            </div>
            <div className="bg-white bg-opacity-10 backdrop-blur-md border border-white border-opacity-20 rounded-xl p-6">
              <div className="text-4xl mb-3">⚡</div>
              <h3 className="text-xl font-bold mb-2">Conflict Resolution</h3>
              <p className="text-indigo-100">Automatically detect and resolve scheme incompatibilities</p>
            </div>
            <div className="bg-white bg-opacity-10 backdrop-blur-md border border-white border-opacity-20 rounded-xl p-6">
              <div className="text-4xl mb-3">🎯</div>
              <h3 className="text-xl font-bold mb-2">Optimal Package</h3>
              <p className="text-indigo-100">Find the best legal combination of scholarships</p>
            </div>
          </div>

          <div className="mt-16 bg-white bg-opacity-5 backdrop-blur-md border border-white border-opacity-20 rounded-xl p-8 max-w-2xl mx-auto">
            <h2 className="text-3xl font-bold mb-4">🤖 Meet FRIYEN</h2>
            <p className="text-indigo-100">
              <strong>Financial Rights Intelligence for Youth Empowerment Navigator</strong>
            </p>
            <p className="text-indigo-200 mt-4">
              Your AI agent that understands scholarship eligibility, resolves conflicts, and finds the perfect package for you.
            </p>
          </div>
        </div>
      </div>
    </div>
  )
}
