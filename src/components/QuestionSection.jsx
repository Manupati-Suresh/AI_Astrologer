import React, { useState } from 'react'
import './QuestionSection.css'

const QuestionSection = ({ userDetails }) => {
  const [question, setQuestion] = useState('')
  const [answer, setAnswer] = useState('')
  const [loading, setLoading] = useState(false)
  const [hasAsked, setHasAsked] = useState(false)

  const handleSubmit = async (e) => {
    e.preventDefault()
    if (!question.trim()) return

    setLoading(true)
    try {
      const response = await fetch('http://localhost:8000/api/astrology/question', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          question: question.trim(),
          userDetails
        }),
      })
      
      if (response.ok) {
        const data = await response.json()
        setAnswer(data.answer)
        setHasAsked(true)
      } else {
        setAnswer('I apologize, but I cannot answer your question at this moment. Please try again later.')
      }
    } catch (error) {
      console.error('Error:', error)
      setAnswer('I apologize, but I cannot answer your question at this moment. Please try again later.')
    } finally {
      setLoading(false)
    }
  }

  const handleNewQuestion = () => {
    setQuestion('')
    setAnswer('')
    setHasAsked(false)
  }

  return (
    <div className="question-section">
      <div className="question-header">
        <h3>🔮 Ask the Oracle</h3>
        <p>Have a specific question about your cosmic journey?</p>
      </div>

      {!hasAsked ? (
        <form className="question-form" onSubmit={handleSubmit}>
          <div className="question-input-group">
            <textarea
              value={question}
              onChange={(e) => setQuestion(e.target.value)}
              placeholder="What would you like to know about your future, relationships, career, or spiritual path?"
              rows={4}
              maxLength={500}
              className="question-textarea"
            />
            <div className="char-count">
              {question.length}/500
            </div>
          </div>
          
          <button 
            type="submit" 
            className="ask-btn"
            disabled={loading || !question.trim()}
          >
            {loading ? (
              <span className="loading">
                <span className="spinner"></span>
                Consulting the Oracle...
              </span>
            ) : (
              <>
                <span className="btn-icon">🌟</span>
                Ask the Oracle
              </>
            )}
          </button>
        </form>
      ) : (
        <div className="answer-section">
          <div className="answer-card">
            <div className="answer-header">
              <h4>Oracle's Wisdom</h4>
              <div className="question-asked">"{question}"</div>
            </div>
            <div className="answer-content">
              <p>{answer}</p>
            </div>
          </div>
          
          <button 
            className="new-question-btn"
            onClick={handleNewQuestion}
          >
            ✨ Ask Another Question
          </button>
        </div>
      )}
    </div>
  )
}

export default QuestionSection
