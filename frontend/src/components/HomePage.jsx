import React, { useState, useEffect } from 'react'
import UploadSection from './UploadSection'
import QuerySection from './QuerySection'
import ResultsSection from './ResultsSection'
import HistorySection from './HistorySection'
import Header from './Header'
import { api } from '../api'

function HomePage({ onNavigateToStatus }) {
  const [codebaseId, setCodebaseId] = useState(null)
  const [uploadInfo, setUploadInfo] = useState(null)
  const [queryResult, setQueryResult] = useState(null)
  const [history, setHistory] = useState([])
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState(null)
  const [success, setSuccess] = useState(null)

  // Load history on mount
  useEffect(() => {
    loadHistory()
  }, [])

  const loadHistory = async () => {
    try {
      const data = await api.getHistory(10)
      setHistory(data)
    } catch (err) {
      console.error('Error loading history:', err)
    }
  }

  const handleUploadSuccess = (data) => {
    setCodebaseId(data.codebase_id)
    setUploadInfo(data)
    setSuccess(`Successfully processed ${data.file_count} files (${data.total_chunks} chunks)`)
    setError(null)
    
    // Clear success message after 5 seconds
    setTimeout(() => setSuccess(null), 5000)
  }

  const handleUploadError = (err) => {
    setError(err.message || 'Upload failed')
    setSuccess(null)
  }

  const handleQuery = async (question) => {
    if (!question.trim()) {
      setError('Please enter a question')
      return
    }

    setLoading(true)
    setError(null)
    setSuccess(null)

    try {
      const result = await api.queryCodebase(question, codebaseId)
      setQueryResult(result)
      
      // Reload history
      await loadHistory()
    } catch (err) {
      setError(err.response?.data?.detail || 'Failed to process query')
    } finally {
      setLoading(false)
    }
  }

  const handleHistoryClick = (item) => {
    setQueryResult({
      answer: item.answer,
      sources: item.sources,
      codebase_id: item.codebase_id,
    })
  }

  const handleClearHistory = async () => {
    if (!window.confirm('Are you sure you want to clear all history?')) {
      return
    }

    try {
      await api.clearHistory()
      setHistory([])
      setSuccess('History cleared')
      setTimeout(() => setSuccess(null), 3000)
    } catch (err) {
      setError('Failed to clear history')
    }
  }

  return (
    <>
      <Header onNavigateToStatus={onNavigateToStatus} />
      
      <main className="main-content">
        {/* Messages */}
        {error && (
          <div className="message message-error">
            <strong>Error:</strong> {error}
          </div>
        )}
        
        {success && (
          <div className="message message-success">
            {success}
          </div>
        )}

        {uploadInfo && (
          <div className="message message-info">
            Codebase loaded: {uploadInfo.file_count} files, {uploadInfo.total_chunks} chunks
          </div>
        )}

        {/* Upload Section */}
        <UploadSection
          onSuccess={handleUploadSuccess}
          onError={handleUploadError}
        />

        {/* Query Section */}
        <QuerySection
          onQuery={handleQuery}
          loading={loading}
        />

        {/* Results Section */}
        {queryResult && (
          <ResultsSection result={queryResult} />
        )}

        {/* History Section */}
        <HistorySection
          history={history}
          onHistoryClick={handleHistoryClick}
          onClearHistory={handleClearHistory}
        />
      </main>
    </>
  )
}

export default HomePage
