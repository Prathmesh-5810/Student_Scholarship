import React from 'react'
import { useNavigate } from 'react-router-dom'

export default function Documents() {
  const navigate = useNavigate()

  return (
    <div className="min-h-screen bg-slate-50 p-8">
      <div className="max-w-4xl mx-auto">
        <h1 className="text-3xl font-bold text-slate-900 mb-6">📄 Documents Checklist</h1>

        <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
          {['Community Certificate', 'Income Certificate', 'Academic Records', 'Mark Sheet', 'Gender Certificate', 'School Certificate'].map((doc, i) => (
            <div key={i} className="bg-white rounded-lg shadow p-6">
              <label className="flex items-center gap-3 cursor-pointer">
                <input type="checkbox" className="w-4 h-4 rounded" />
                <span className="font-medium text-slate-900">{doc}</span>
              </label>
            </div>
          ))}
        </div>

        <div className="flex gap-4 mt-8">
          <button onClick={() => navigate('/schemes')} className="px-6 py-2 bg-indigo-600 text-white rounded-lg hover:bg-indigo-700">
            View All Schemes →
          </button>
          <button onClick={() => navigate('/best-benefit')} className="px-6 py-2 border border-slate-300 rounded-lg hover:bg-slate-50">
            Back
          </button>
        </div>
      </div>
    </div>
  )
}
