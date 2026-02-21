'use client';

import { useState } from 'react';
import PainPointList from './components/PainPointList';

interface PainPoint {
  category: string;
  pain_point: string;
  description: string;
}

interface PainPointResponse {
  company: string;
  industry: string | null;
  company_size: string | null;
  pain_points: PainPoint[];
}

export default function Home() {
  const [company, setCompany] = useState('');
  const [loading, setLoading] = useState(false);
  const [results, setResults] = useState<PainPointResponse | null>(null);
  const [error, setError] = useState('');

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    
    if (!company.trim()) {
      setError('Please enter a company name or website URL');
      return;
    }

    setLoading(true);
    setError('');
    setResults(null);

    try {
      const apiUrl = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';
      const response = await fetch(`${apiUrl}/api/pain-points`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ company: company.trim() }),
      });

      if (!response.ok) {
        throw new Error('Failed to fetch pain points');
      }

      const data = await response.json();
      setResults(data);
    } catch (err) {
      setError('Failed to generate pain points. Please try again.');
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 via-white to-purple-50">
      {/* Header */}
      <header className="bg-white shadow-sm">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-6">
          <h1 className="text-2xl font-bold text-gray-900">
            🎯 Pain Point Finder
          </h1>
        </div>
      </header>

      {/* Main Content */}
      <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-12">
        {/* Hero Section */}
        <div className="text-center mb-12">
          <h2 className="text-4xl md:text-5xl font-bold text-gray-900 mb-4">
            Stop Guessing, Start Selling:<br />
            <span className="text-blue-600">Uncover Your Prospect&apos;s Hidden Pain Points</span>
          </h2>
          <p className="text-xl text-gray-600 max-w-3xl mx-auto">
            Effortlessly identify potential challenges your prospects face, even with limited information. 
            Turn cold outreach into warm conversations.
          </p>
        </div>

        {/* Search Form */}
        <div className="max-w-2xl mx-auto mb-12">
          <form onSubmit={handleSubmit} className="bg-white rounded-lg shadow-lg p-8">
            <label htmlFor="company" className="block text-sm font-medium text-gray-700 mb-2">
              Company Name or Website URL
            </label>
            <div className="flex gap-4">
              <input
                type="text"
                id="company"
                value={company}
                onChange={(e) => setCompany(e.target.value)}
                placeholder="e.g., Salesforce or salesforce.com"
                className="flex-1 px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
                disabled={loading}
              />
              <button
                type="submit"
                disabled={loading}
                className="px-8 py-3 bg-blue-600 text-white font-semibold rounded-lg hover:bg-blue-700 disabled:bg-gray-400 disabled:cursor-not-allowed transition-colors"
              >
                {loading ? (
                  <span className="flex items-center gap-2">
                    <svg className="animate-spin h-5 w-5" viewBox="0 0 24 24">
                      <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4" fill="none" />
                      <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z" />
                    </svg>
                    Finding...
                  </span>
                ) : (
                  'Find Pain Points Now'
                )}
              </button>
            </div>
            {error && (
              <p className="mt-2 text-sm text-red-600">{error}</p>
            )}
          </form>
        </div>

        {/* Results */}
        {results && (
          <div className="max-w-4xl mx-auto">
            <div className="bg-white rounded-lg shadow-lg p-8 mb-6">
              <h3 className="text-2xl font-bold text-gray-900 mb-2">
                Results for: {results.company}
              </h3>
              <div className="flex gap-4 text-sm text-gray-600">
                {results.industry && (
                  <span className="bg-blue-100 text-blue-800 px-3 py-1 rounded-full">
                    Industry: {results.industry}
                  </span>
                )}
                {results.company_size && (
                  <span className="bg-purple-100 text-purple-800 px-3 py-1 rounded-full">
                    Size: {results.company_size}
                  </span>
                )}
              </div>
            </div>
            
            <PainPointList painPoints={results.pain_points} />
          </div>
        )}

        {/* Features Section */}
        {!results && (
          <div className="max-w-5xl mx-auto mt-16">
            <div className="grid md:grid-cols-3 gap-8">
              <div className="text-center">
                <div className="bg-blue-100 w-16 h-16 rounded-full flex items-center justify-center mx-auto mb-4">
                  <svg className="w-8 h-8 text-blue-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M13 10V3L4 14h7v7l9-11h-7z" />
                  </svg>
                </div>
                <h3 className="text-lg font-semibold mb-2">Lightning Fast</h3>
                <p className="text-gray-600">Get instant insights in seconds, not hours of manual research</p>
              </div>
              
              <div className="text-center">
                <div className="bg-purple-100 w-16 h-16 rounded-full flex items-center justify-center mx-auto mb-4">
                  <svg className="w-8 h-8 text-purple-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z" />
                  </svg>
                </div>
                <h3 className="text-lg font-semibold mb-2">Industry Specific</h3>
                <p className="text-gray-600">Tailored pain points based on industry and company size</p>
              </div>
              
              <div className="text-center">
                <div className="bg-green-100 w-16 h-16 rounded-full flex items-center justify-center mx-auto mb-4">
                  <svg className="w-8 h-8 text-green-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M7 8h10M7 12h4m1 8l-4-4H5a2 2 0 01-2-2V6a2 2 0 012-2h14a2 2 0 012 2v8a2 2 0 01-2 2h-3l-4 4z" />
                  </svg>
                </div>
                <h3 className="text-lg font-semibold mb-2">Better Conversations</h3>
                <p className="text-gray-600">Turn generic pitches into personalized, relevant outreach</p>
              </div>
            </div>
          </div>
        )}
      </main>

      {/* Footer */}
      <footer className="bg-white border-t border-gray-200 mt-20">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-6 text-center text-gray-600">
          <p>Pain Point Finder - Turning research into revenue</p>
        </div>
      </footer>
    </div>
  );
}
