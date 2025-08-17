import React from 'react'
import './AstrologyReading.css'

const AstrologyReading = ({ userDetails, astrologyData, onNewReading }) => {
  if (!astrologyData) {
    return (
      <div className="reading-container">
        <div className="loading-state">
          <div className="cosmic-loader">🌟</div>
          <p>Analyzing your cosmic blueprint...</p>
        </div>
      </div>
    )
  }

  const { zodiacSign, moonSign, risingSign, personality, dailyPrediction, compatibility } = astrologyData

  return (
    <div className="astrology-reading">
      <div className="reading-header">
        <h2>Your Cosmic Reading</h2>
        <p>Hello {userDetails.name}, here's what the stars reveal about you</p>
        <button className="new-reading-btn" onClick={onNewReading}>
          ✨ New Reading
        </button>
      </div>

      <div className="reading-sections">
        <div className="sign-cards">
          <div className="sign-card">
            <div className="sign-icon">{zodiacSign.symbol}</div>
            <h3>Sun Sign</h3>
            <h4>{zodiacSign.name}</h4>
            <p>{zodiacSign.description}</p>
          </div>

          <div className="sign-card">
            <div className="sign-icon">{moonSign.symbol}</div>
            <h3>Moon Sign</h3>
            <h4>{moonSign.name}</h4>
            <p>{moonSign.description}</p>
          </div>

          <div className="sign-card">
            <div className="sign-icon">{risingSign.symbol}</div>
            <h3>Rising Sign</h3>
            <h4>{risingSign.name}</h4>
            <p>{risingSign.description}</p>
          </div>
        </div>

        <div className="personality-section">
          <h3>🌟 Personality Insights</h3>
          <div className="personality-traits">
            {personality.traits.map((trait, index) => (
              <div key={index} className="trait-card">
                <h4>{trait.category}</h4>
                <p>{trait.description}</p>
              </div>
            ))}
          </div>
        </div>

        <div className="prediction-section">
          <h3>🔮 Today's Cosmic Guidance</h3>
          <div className="prediction-card">
            <p>{dailyPrediction.message}</p>
            <div className="prediction-details">
              <div className="detail">
                <span className="label">Lucky Color:</span>
                <span className="value">{dailyPrediction.luckyColor}</span>
              </div>
              <div className="detail">
                <span className="label">Lucky Number:</span>
                <span className="value">{dailyPrediction.luckyNumber}</span>
              </div>
              <div className="detail">
                <span className="label">Mood:</span>
                <span className="value">{dailyPrediction.mood}</span>
              </div>
            </div>
          </div>
        </div>

        <div className="compatibility-section">
          <h3>💫 Compatibility Insights</h3>
          <div className="compatibility-grid">
            <div className="compatibility-item">
              <span className="comp-label">Most Compatible:</span>
              <span className="comp-value">{compatibility.mostCompatible.join(', ')}</span>
            </div>
            <div className="compatibility-item">
              <span className="comp-label">Challenging:</span>
              <span className="comp-value">{compatibility.challenging.join(', ')}</span>
            </div>
          </div>
        </div>
      </div>
    </div>
  )
}

export default AstrologyReading
