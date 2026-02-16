import React, { useState } from 'react'

function QuerySection({ onQuery, loading }) {
  const [question, setQuestion] = useState('')

  const handleSubmit = (e) => {
    e.preventDefault()
    if (question.trim()) {
      onQuery(question)
    }
  }

  const handleExampleClick = (exampleQuestion) => {
    setQuestion(exampleQuestion)
  }

  const exampleQuestions = [
    "Where is authentication handled?",
    "How are retries implemented?",
    "Where is database connection configured?",
    "How is error handling done?",
  ]

  return (
    <section className="query-section">
      <h2>Ask a Question</h2>
      
      <form onSubmit={handleSubmit}>
        <div className="query-input-group">
          <input
            type="text"
            className="query-input"
            placeholder="e.g., Where is authentication handled?"
            value={question}
            onChange={(e) => setQuestion(e.target.value)}
            disabled={loading}
          />
          
          <button
            type="submit"
            className="btn"
            disabled={loading || !question.trim()}
          >
            {loading ? 'Searching...' : 'Ask'}
          </button>
        </div>
      </form>

      <div style={{ marginTop: '1rem' }}>
        <p style={{ fontSize: '0.9rem', color: 'var(--text-secondary)', marginBottom: '0.5rem' }}>
          Example questions:
        </p>
        <div style={{ display: 'flex', flexWrap: 'wrap', gap: '0.5rem' }}>
          {exampleQuestions.map((example, idx) => (
            <button
              key={idx}
              onClick={() => handleExampleClick(example)}
              className="btn-secondary"
              disabled={loading}
            >
              {example}
            </button>
          ))}
        </div>
      </div>
    </section>
  )
}

export default QuerySection
