import React from 'react'
import { useNavigate } from 'react-router-dom'

export default function EligibilityWizard() {
  const navigate = useNavigate()

  return (
    <div className="min-h-screen bg-slate-50 p-8">
      <div className="max-w-2xl mx-auto">
        <h1 className="text-3xl font-bold text-slate-900 mb-6">Eligibility Wizard</h1>
        <div className="bg-white rounded-lg shadow p-8">
          <p className="text-slate-600 mb-6">Fill your details to check scholarship eligibility</p>
          <div className="space-y-4">
            <input type="text" placeholder="Full Name" className="w-full px-4 py-2 border border-slate-300 rounded-lg" />
            <input type="number" placeholder="Age" className="w-full px-4 py-2 border border-slate-300 rounded-lg" />
            <input type="number" placeholder="Annual Income (₹)" className="w-full px-4 py-2 border border-slate-300 rounded-lg" />
            <select className="w-full px-4 py-2 border border-slate-300 rounded-lg">
              <option>Select Community</option>
              <option>OC</option>
              <option>BC</option>
              <option>SC</option>
              <option>ST</option>
            </select>
          </div>
          <div className="flex gap-4 mt-8">
            <button onClick={() => navigate('/results')} className="px-6 py-2 bg-indigo-600 text-white rounded-lg hover:bg-indigo-700">
              Check Eligibility
            </button>
            <button onClick={() => navigate('/')} className="px-6 py-2 border border-slate-300 rounded-lg hover:bg-slate-50">
              Back
            </button>
          </div>
        </div>
      </div>
    </div>
  )
}
