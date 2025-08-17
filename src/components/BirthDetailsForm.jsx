import React, { useState } from 'react'
import './BirthDetailsForm.css'

const BirthDetailsForm = ({ onSubmit, loading }) => {
  const [formData, setFormData] = useState({
    name: '',
    birthDate: '',
    birthTime: '',
    birthPlace: ''
  })
  const [errors, setErrors] = useState({})

  const handleChange = (e) => {
    const { name, value } = e.target
    setFormData(prev => ({
      ...prev,
      [name]: value
    }))
    // Clear error when user starts typing
    if (errors[name]) {
      setErrors(prev => ({
        ...prev,
        [name]: ''
      }))
    }
  }

  const validateForm = () => {
    const newErrors = {}
    
    if (!formData.name.trim()) {
      newErrors.name = 'Name is required'
    }
    
    if (!formData.birthDate) {
      newErrors.birthDate = 'Birth date is required'
    }
    
    if (!formData.birthTime) {
      newErrors.birthTime = 'Birth time is required'
    }
    
    if (!formData.birthPlace.trim()) {
      newErrors.birthPlace = 'Birth place is required'
    }
    
    setErrors(newErrors)
    return Object.keys(newErrors).length === 0
  }

  const handleSubmit = (e) => {
    e.preventDefault()
    if (validateForm()) {
      onSubmit(formData)
    }
  }

  return (
    <div className="birth-form-container">
      <div className="form-header">
        <h2>Enter Your Birth Details</h2>
        <p>Unlock the secrets of your cosmic blueprint</p>
      </div>
      
      <form className="birth-form" onSubmit={handleSubmit}>
        <div className="form-group">
          <label htmlFor="name">Full Name</label>
          <input
            type="text"
            id="name"
            name="name"
            value={formData.name}
            onChange={handleChange}
            placeholder="Enter your full name"
            className={errors.name ? 'error' : ''}
          />
          {errors.name && <span className="error-message">{errors.name}</span>}
        </div>

        <div className="form-row">
          <div className="form-group">
            <label htmlFor="birthDate">Birth Date</label>
            <input
              type="date"
              id="birthDate"
              name="birthDate"
              value={formData.birthDate}
              onChange={handleChange}
              className={errors.birthDate ? 'error' : ''}
            />
            {errors.birthDate && <span className="error-message">{errors.birthDate}</span>}
          </div>

          <div className="form-group">
            <label htmlFor="birthTime">Birth Time</label>
            <input
              type="time"
              id="birthTime"
              name="birthTime"
              value={formData.birthTime}
              onChange={handleChange}
              className={errors.birthTime ? 'error' : ''}
            />
            {errors.birthTime && <span className="error-message">{errors.birthTime}</span>}
          </div>
        </div>

        <div className="form-group">
          <label htmlFor="birthPlace">Birth Place</label>
          <input
            type="text"
            id="birthPlace"
            name="birthPlace"
            value={formData.birthPlace}
            onChange={handleChange}
            placeholder="City, State/Province, Country"
            className={errors.birthPlace ? 'error' : ''}
          />
          {errors.birthPlace && <span className="error-message">{errors.birthPlace}</span>}
        </div>

        <button 
          type="submit" 
          className="submit-btn"
          disabled={loading}
        >
          {loading ? (
            <span className="loading">
              <span className="spinner"></span>
              Consulting the Stars...
            </span>
          ) : (
            <>
              <span className="btn-icon">🔮</span>
              Get My Reading
            </>
          )}
        </button>
      </form>
    </div>
  )
}

export default BirthDetailsForm
