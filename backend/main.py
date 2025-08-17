from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from datetime import datetime, date, time
from typing import Optional
import uvicorn

from astrology_engine import AstrologyEngine

app = FastAPI(title="AI Astrologer API", version="1.0.0")

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize astrology engine
astrology_engine = AstrologyEngine()

class BirthDetails(BaseModel):
    name: str
    birthDate: str
    birthTime: str
    birthPlace: str

class QuestionRequest(BaseModel):
    question: str
    userDetails: BirthDetails

@app.get("/")
async def root():
    return {"message": "AI Astrologer API is running"}

@app.post("/api/astrology/reading")
async def get_astrology_reading(details: BirthDetails):
    """Generate comprehensive astrology reading based on birth details"""
    try:
        # Parse birth details
        birth_datetime = datetime.fromisoformat(f"{details.birthDate}T{details.birthTime}")
        
        # Generate astrology reading
        reading = astrology_engine.generate_reading(
            name=details.name,
            birth_date=birth_datetime.date(),
            birth_time=birth_datetime.time(),
            birth_place=details.birthPlace
        )
        
        return reading
    except Exception as e:
        return {"error": f"Failed to generate reading: {str(e)}"}

@app.post("/api/astrology/question")
async def answer_question(request: QuestionRequest):
    """Answer free-text astrology questions"""
    try:
        # Parse birth details for context
        birth_datetime = datetime.fromisoformat(f"{request.userDetails.birthDate}T{request.userDetails.birthTime}")
        
        # Generate answer based on question and user context
        answer = astrology_engine.answer_question(
            question=request.question,
            name=request.userDetails.name,
            birth_date=birth_datetime.date(),
            birth_time=birth_datetime.time(),
            birth_place=request.userDetails.birthPlace
        )
        
        return {"answer": answer}
    except Exception as e:
        return {"answer": "I apologize, but I cannot answer your question at this moment. Please try again later."}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
