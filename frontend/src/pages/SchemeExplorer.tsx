import React, { useState } from 'react'
import { useNavigate } from 'react-router-dom'

export default function SchemeExplorer() {
  const navigate = useNavigate()
  const [search, setSearch] = useState('')

  const schemes = [
    { name: 'PM YASASVI', benefit: '₹36,000', category: 'OBC/EBC' },
    { name: 'AICTE Pragati', benefit: '₹50,000', category: 'Female' },
    { name: 'Post-Matric SC/ST', benefit: '₹60,000', category: 'SC/ST' },
    { name: 'Pudhumai Penn', benefit: '₹12,000', category: 'Female' },
    { name: 'NMMSS', benefit: '₹12,000', category: 'Merit-based' },
    { name: 'First Gen Tuition', benefit: '₹25,000', category: 'First Graduate' },
  ]

  const filtered = schemes.filter(s =>
    s.name.toLowerCase().includes(search.toLowerCase())
  )

  return (
    <div className="min-h-screen bg-slate-50 p-8">
      <div className="max-w-4xl mx-auto">
        <h1 className="text-3xl font-bold text-slate-900 mb-6">🎓 All Scholarship Schemes</h1>

        <input
          type="text"
          placeholder="Search schemes..."
          value={search}
          onChange={e => setSearch(e.target.value)}
          className="w-full px-4 py-2 border border-slate-300 rounded-lg mb-6 focus:outline-none focus:ring-2 focus:ring-indigo-500"
        />

        <div className="grid grid-cols-1 md:grid-cols-2 gap-6 mb-8">
          {filtered.map((scheme, i) => (
            <div key={i} className="bg-white rounded-lg shadow hover:shadow-lg transition p-6">
              <h3 className="text-lg font-bold text-slate-900">{scheme.name}</h3>
              <p className="text-slate-600 text-sm mb-3">{scheme.category}</p>
              <div className="text-2xl font-bold text-indigo-600 mb-4">{scheme.benefit}</div>
              <button className="w-full py-2 bg-indigo-50 text-indigo-600 rounded hover:bg-indigo-100 transition text-sm font-medium">
                Check Eligibility
              </button>
            </div>
          ))}
        </div>

        <div className="flex gap-4">
          <button onClick={() => navigate('/documents')} className="px-6 py-2 border border-slate-300 rounded-lg hover:bg-slate-50">
            Back
          </button>
          <button onClick={() => navigate('/')} className="px-6 py-2 bg-indigo-600 text-white rounded-lg hover:bg-indigo-700">
            Back to Home
          </button>
        </div>
      </div>
    </div>
  )
}
