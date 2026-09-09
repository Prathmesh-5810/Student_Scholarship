import React from 'react'
import { useNavigate } from 'react-router-dom'

export default function BestBenefit() {
  const navigate = useNavigate()

  return (
    <div className="min-h-screen bg-slate-50 p-8">
      <div className="max-w-4xl mx-auto">
        <h1 className="text-3xl font-bold text-slate-900 mb-6">Your Best Benefit Package</h1>

        <div className="bg-gradient-to-br from-indigo-600 to-indigo-700 text-white rounded-lg shadow-lg p-8 mb-8">
          <p className="text-indigo-100 mb-2">Total Annual Benefit</p>
          <div className="text-5xl font-bold">₹99,000</div>
          <p className="text-indigo-200 mt-2">3 compatible schemes with zero conflicts</p>
        </div>

        <div className="space-y-4 mb-8">
          <h2 className="text-2xl font-bold text-slate-900">Selected Schemes</h2>
          {[1, 2, 3].map(i => (
            <div key={i} className="bg-white rounded-lg shadow p-6 border-l-4 border-green-500">
              <div className="flex justify-between items-start">
                <div>
                  <h3 className="text-lg font-bold text-slate-900">Scholarship Scheme {i}</h3>
                  <p className="text-slate-600">State Welfare Department</p>
                </div>
                <div className="text-right">
                  <div className="text-2xl font-bold text-green-600">₹{30000 + i * 5000}</div>
                </div>
              </div>
            </div>
          ))}
        </div>

        <div className="flex gap-4">
          <button onClick={() => navigate('/documents')} className="px-6 py-2 bg-indigo-600 text-white rounded-lg hover:bg-indigo-700">
            View Documents Needed →
          </button>
          <button onClick={() => navigate('/results')} className="px-6 py-2 border border-slate-300 rounded-lg hover:bg-slate-50">
            Back
          </button>
        </div>
      </div>
    </div>
  )
}
