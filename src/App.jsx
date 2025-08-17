import React, { useState } from 'react'
import Header from './components/Header'
import BirthDetailsForm from './components/BirthDetailsForm'
import AstrologyReading from './components/AstrologyReading'
import QuestionSection from './components/QuestionSection'
import './App.css'

function App() {
  const [userDetails, setUserDetails] = useState(null)
  const [astrologyData, setAstrologyData] = useState(null)
  const [loading, setLoading] = useState(false)

  const handleFormSubmit = async (details) => {
    setLoading(true)
    try {
      const response = await fetch('http://localhost:8000/api/astrology/reading', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify(details),
      })
      
      if (response.ok) {
        const data = await response.json()
        setUserDetails(details)
        setAstrologyData(data)
      } else {
        console.error('Failed to get astrology reading')
      }
    } catch (error) {
      console.error('Error:', error)
    } finally {
      setLoading(false)
    }
  }

  const handleNewReading = () => {
    setUserDetails(null)
    setAstrologyData(null)
  }

  return (
    <div className="app">
      <Header />
      <main className="main-content">
        {!userDetails ? (
          <BirthDetailsForm onSubmit={handleFormSubmit} loading={loading} />
        ) : (
          <div className="reading-container">
            <AstrologyReading 
              userDetails={userDetails} 
              astrologyData={astrologyData}
              onNewReading={handleNewReading}
            />
            <QuestionSection userDetails={userDetails} />
          </div>
        )}
      </main>
    </div>
  )
}

export default App
