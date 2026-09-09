import React from 'react'
import { useNavigate } from 'react-router-dom'

export default function Results() {
  const navigate = useNavigate()

  return (
    <div className="min-h-screen bg-slate-50 p-8">
      <div className="max-w-4xl mx-auto">
        <h1 className="text-3xl font-bold text-slate-900 mb-6">Your Eligibility Results</h1>

        <div className="grid grid-cols-3 gap-4 mb-8">
          <div className="bg-white rounded-lg shadow p-6 border-l-4 border-green-500">
            <div className="text-3xl font-bold text-green-600">3</div>
            <p className="text-slate-600">Eligible</p>
          </div>
          <div className="bg-white rounded-lg shadow p-6 border-l-4 border-red-500">
            <div className="text-3xl font-bold text-red-600">2</div>
            <p className="text-slate-600">Not Eligible</p>
          </div>
          <div className="bg-white rounded-lg shadow p-6 border-l-4 border-blue-500">
            <div className="text-3xl font-bold text-blue-600">₹99K</div>
            <p className="text-slate-600">Total Benefit</p>
          </div>
        </div>

        <div className="space-y-4 mb-8">
          {[1, 2, 3].map(i => (
            <div key={i} className="bg-white rounded-lg shadow p-6">
              <h3 className="text-lg font-bold text-slate-900">Scheme {i}</h3>
              <p className="text-slate-600">₹{30000 + i * 5000} annual benefit</p>
              <span className="inline-block mt-2 px-3 py-1 bg-green-100 text-green-800 text-sm rounded-full">✓ Eligible</span>
            </div>
          ))}
        </div>

        <div className="flex gap-4">
          <button onClick={() => navigate('/best-benefit')} className="px-6 py-2 bg-indigo-600 text-white rounded-lg hover:bg-indigo-700">
            View Best Package →
          </button>
          <button onClick={() => navigate('/')} className="px-6 py-2 border border-slate-300 rounded-lg hover:bg-slate-50">
            Back
          </button>
        </div>
      </div>
    </div>
  )
}
