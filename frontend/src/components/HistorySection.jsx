import React from 'react'

function HistorySection({ history, onHistoryClick, onClearHistory }) {
  const formatDate = (timestamp) => {
    const date = new Date(timestamp)
    return date.toLocaleString()
  }

  return (
    <section className="history-section">
      <div className="history-header">
        <h2>Recent Questions (Last 10)</h2>
        {history.length > 0 && (
          <button onClick={onClearHistory} className="btn-secondary">
            Clear History
          </button>
        )}
      </div>

      {history.length === 0 ? (
        <div className="empty-state">
          <p>No questions asked yet. Start by uploading a codebase and asking a question!</p>
        </div>
      ) : (
        <div className="history-list">
          {history.map((item) => (
            <div
              key={item.id}
              className="history-item"
              onClick={() => onHistoryClick(item)}
            >
              <div className="history-question">{item.question}</div>
              <div className="history-meta">
                <span>{formatDate(item.timestamp)}</span>
                <span>•</span>
                <span>{item.sources.length} sources</span>
              </div>
            </div>
          ))}
        </div>
      )}
    </section>
  )
}

export default HistorySection
