import React from 'react'

function Header({ onNavigateToStatus }) {
  return (
    <header className="header">
      <div className="header-content">
        <div>
          <h1>Codebase Q&A</h1>
          <p className="header-subtitle">
            Ask questions about your codebase with AI-powered search
          </p>
        </div>
        
        <a
          href="#"
          className="status-link"
          onClick={(e) => {
            e.preventDefault()
            onNavigateToStatus()
          }}
        >
          System Status
        </a>
      </div>
    </header>
  )
}

export default Header
