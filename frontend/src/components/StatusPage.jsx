import React, { useState, useEffect } from 'react'
import { api } from '../api'

function StatusPage({ onNavigateToHome }) {
  const [status, setStatus] = useState(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)

  useEffect(() => {
    loadStatus()
  }, [])

  const loadStatus = async () => {
    setLoading(true)
    setError(null)

    try {
      const data = await api.getStatus()
      setStatus(data)
    } catch (err) {
      setError('Failed to load status')
    } finally {
      setLoading(false)
    }
  }

  const getStatusClass = (value) => {
    return value === 'ok' ? 'status-ok' : 'status-error'
  }

  const getStatusText = (value) => {
    return value === 'ok' ? 'OK' : 'ERROR'
  }

  return (
    <div className="status-page">
      <div className="status-card">
        <h1>System Status</h1>

        {loading && (
          <div className="loading">
            <div className="spinner"></div>
            <p>Checking system status...</p>
          </div>
        )}

        {error && (
          <div className="message message-error">
            {error}
          </div>
        )}

        {status && !loading && (
          <div>
            <div className="status-item">
              <span className="status-label">Backend</span>
              <span className={`status-value ${getStatusClass(status.backend)}`}>
                {getStatusText(status.backend)}
              </span>
            </div>

            <div className="status-item">
              <span className="status-label">Database</span>
              <span className={`status-value ${getStatusClass(status.database)}`}>
                {getStatusText(status.database)}
              </span>
            </div>

            <div className="status-item">
              <span className="status-label">LLM (OpenAI)</span>
              <span className={`status-value ${getStatusClass(status.llm)}`}>
                {getStatusText(status.llm)}
              </span>
            </div>

            {status.details && Object.keys(status.details).length > 0 && (
              <div style={{ marginTop: '2rem' }}>
                <h3 style={{ marginBottom: '1rem', fontSize: '1.1rem' }}>Details</h3>
                {Object.entries(status.details).map(([key, value]) => (
                  <div key={key} className="status-item">
                    <span className="status-label">{key}</span>
                    <span style={{ color: 'var(--text-secondary)', fontSize: '0.9rem' }}>
                      {value}
                    </span>
                  </div>
                ))}
              </div>
            )}
          </div>
        )}

        <a
          href="#"
          className="back-link"
          onClick={(e) => {
            e.preventDefault()
            onNavigateToHome()
          }}
        >
          ← Back to Home
        </a>
      </div>
    </div>
  )
}

export default StatusPage
