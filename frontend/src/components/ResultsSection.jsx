import React, { useState } from 'react'

function SourceItem({ source }) {
  const [isExpanded, setIsExpanded] = useState(false)

  return (
    <div className="source-item">
      <div className="source-header" onClick={() => setIsExpanded(!isExpanded)}>
        <div className="source-info">
          <div className="source-file">{source.file_path}</div>
          <div className="source-lines">
            Lines {source.start_line}-{source.end_line}
          </div>
        </div>
        <span className="toggle-icon">{isExpanded ? '−' : '+'}</span>
      </div>
      
      {isExpanded && (
        <div className="source-content">
          <pre><code>{source.snippet}</code></pre>
        </div>
      )}
    </div>
  )
}

function ResultsSection({ result }) {
  return (
    <section className="results-section">
      <h2>Answer</h2>
      
      <div className="answer-box">
        <p>{result.answer}</p>
      </div>

      {result.sources && result.sources.length > 0 && (
        <>
          <h3 style={{ marginBottom: '1rem', fontSize: '1.1rem' }}>
            Sources ({result.sources.length})
          </h3>
          
          <div className="sources-list">
            {result.sources.map((source, idx) => (
              <SourceItem key={idx} source={source} />
            ))}
          </div>
        </>
      )}
    </section>
  )
}

export default ResultsSection
