import React from 'react'
import './Header.css'

const Header = () => {
  return (
    <header className="header">
      <div className="header-content">
        <div className="logo">
          <span className="logo-icon">✨</span>
          <h1 className="logo-text">AI Astrologer</h1>
        </div>
        <p className="tagline">Your Personal Cosmic Guide</p>
      </div>
      <div className="cosmic-bg">
        <div className="star star-1">⭐</div>
        <div className="star star-2">✨</div>
        <div className="star star-3">🌟</div>
        <div className="star star-4">💫</div>
      </div>
    </header>
  )
}

export default Header
