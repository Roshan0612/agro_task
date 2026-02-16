import React, { useState } from 'react'
import HomePage from './components/HomePage'
import StatusPage from './components/StatusPage'

function App() {
  const [currentPage, setCurrentPage] = useState('home')

  return (
    <div className="app">
      {currentPage === 'home' ? (
        <HomePage onNavigateToStatus={() => setCurrentPage('status')} />
      ) : (
        <StatusPage onNavigateToHome={() => setCurrentPage('home')} />
      )}
    </div>
  )
}

export default App
