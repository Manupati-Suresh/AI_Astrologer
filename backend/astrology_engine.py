from datetime import date, time, datetime
from typing import Dict, List, Any
import random
import calendar

class AstrologyEngine:
    def __init__(self):
        self.zodiac_signs = {
            "Aries": {
                "dates": [(3, 21), (4, 19)],
                "symbol": "♈",
                "element": "Fire",
                "quality": "Cardinal",
                "ruling_planet": "Mars",
                "description": "Bold, pioneering, and energetic. You're a natural leader with an adventurous spirit.",
                "traits": ["Leadership", "Courage", "Independence", "Impulsiveness"]
            },
            "Taurus": {
                "dates": [(4, 20), (5, 20)],
                "symbol": "♉",
                "element": "Earth",
                "quality": "Fixed",
                "ruling_planet": "Venus",
                "description": "Reliable, practical, and devoted. You appreciate beauty and comfort in life.",
                "traits": ["Stability", "Determination", "Sensuality", "Stubbornness"]
            },
            "Gemini": {
                "dates": [(5, 21), (6, 20)],
                "symbol": "♊",
                "element": "Air",
                "quality": "Mutable",
                "ruling_planet": "Mercury",
                "description": "Curious, adaptable, and communicative. You have a quick wit and love learning.",
                "traits": ["Communication", "Adaptability", "Intelligence", "Restlessness"]
            },
            "Cancer": {
                "dates": [(6, 21), (7, 22)],
                "symbol": "♋",
                "element": "Water",
                "quality": "Cardinal",
                "ruling_planet": "Moon",
                "description": "Nurturing, intuitive, and protective. You have deep emotional intelligence.",
                "traits": ["Empathy", "Intuition", "Protection", "Moodiness"]
            },
            "Leo": {
                "dates": [(7, 23), (8, 22)],
                "symbol": "♌",
                "element": "Fire",
                "quality": "Fixed",
                "ruling_planet": "Sun",
                "description": "Confident, generous, and dramatic. You shine brightly and inspire others.",
                "traits": ["Confidence", "Creativity", "Generosity", "Pride"]
            },
            "Virgo": {
                "dates": [(8, 23), (9, 22)],
                "symbol": "♍",
                "element": "Earth",
                "quality": "Mutable",
                "ruling_planet": "Mercury",
                "description": "Analytical, helpful, and perfectionist. You have an eye for detail and improvement.",
                "traits": ["Analysis", "Service", "Perfectionism", "Criticism"]
            },
            "Libra": {
                "dates": [(9, 23), (10, 22)],
                "symbol": "♎",
                "element": "Air",
                "quality": "Cardinal",
                "ruling_planet": "Venus",
                "description": "Diplomatic, charming, and balanced. You seek harmony and beauty in all things.",
                "traits": ["Balance", "Diplomacy", "Aesthetics", "Indecision"]
            },
            "Scorpio": {
                "dates": [(10, 23), (11, 21)],
                "symbol": "♏",
                "element": "Water",
                "quality": "Fixed",
                "ruling_planet": "Pluto",
                "description": "Intense, mysterious, and transformative. You have profound depth and insight.",
                "traits": ["Intensity", "Mystery", "Transformation", "Jealousy"]
            },
            "Sagittarius": {
                "dates": [(11, 22), (12, 21)],
                "symbol": "♐",
                "element": "Fire",
                "quality": "Mutable",
                "ruling_planet": "Jupiter",
                "description": "Optimistic, adventurous, and philosophical. You seek truth and new experiences.",
                "traits": ["Adventure", "Philosophy", "Optimism", "Restlessness"]
            },
            "Capricorn": {
                "dates": [(12, 22), (12, 31), (1, 1), (1, 19)],
                "symbol": "♑",
                "element": "Earth",
                "quality": "Cardinal",
                "ruling_planet": "Saturn",
                "description": "Ambitious, disciplined, and responsible. You build lasting foundations for success.",
                "traits": ["Ambition", "Discipline", "Responsibility", "Pessimism"]
            },
            "Aquarius": {
                "dates": [(1, 20), (2, 18)],
                "symbol": "♒",
                "element": "Air",
                "quality": "Fixed",
                "ruling_planet": "Uranus",
                "description": "Independent, innovative, and humanitarian. You're ahead of your time.",
                "traits": ["Innovation", "Independence", "Humanitarianism", "Detachment"]
            },
            "Pisces": {
                "dates": [(2, 19), (3, 20)],
                "symbol": "♓",
                "element": "Water",
                "quality": "Mutable",
                "ruling_planet": "Neptune",
                "description": "Compassionate, artistic, and intuitive. You have a deep connection to the spiritual realm.",
                "traits": ["Compassion", "Creativity", "Intuition", "Escapism"]
            }
        }
        
        self.compatibility_matrix = {
            "Aries": {"compatible": ["Leo", "Sagittarius", "Gemini"], "challenging": ["Cancer", "Capricorn"]},
            "Taurus": {"compatible": ["Virgo", "Capricorn", "Cancer"], "challenging": ["Leo", "Aquarius"]},
            "Gemini": {"compatible": ["Libra", "Aquarius", "Aries"], "challenging": ["Virgo", "Pisces"]},
            "Cancer": {"compatible": ["Scorpio", "Pisces", "Taurus"], "challenging": ["Aries", "Libra"]},
            "Leo": {"compatible": ["Aries", "Sagittarius", "Gemini"], "challenging": ["Taurus", "Scorpio"]},
            "Virgo": {"compatible": ["Taurus", "Capricorn", "Cancer"], "challenging": ["Gemini", "Sagittarius"]},
            "Libra": {"compatible": ["Gemini", "Aquarius", "Leo"], "challenging": ["Cancer", "Capricorn"]},
            "Scorpio": {"compatible": ["Cancer", "Pisces", "Virgo"], "challenging": ["Leo", "Aquarius"]},
            "Sagittarius": {"compatible": ["Aries", "Leo", "Libra"], "challenging": ["Virgo", "Pisces"]},
            "Capricorn": {"compatible": ["Taurus", "Virgo", "Scorpio"], "challenging": ["Aries", "Libra"]},
            "Aquarius": {"compatible": ["Gemini", "Libra", "Sagittarius"], "challenging": ["Taurus", "Scorpio"]},
            "Pisces": {"compatible": ["Cancer", "Scorpio", "Capricorn"], "challenging": ["Gemini", "Sagittarius"]}
        }
        
        self.daily_predictions = [
            "Today brings opportunities for growth and new beginnings. Trust your instincts.",
            "The cosmic energies favor creativity and self-expression. Let your talents shine.",
            "Focus on relationships and communication today. Important connections await.",
            "Your intuition is heightened. Pay attention to subtle signs and synchronicities.",
            "A day for practical matters and organization. Structure will serve you well.",
            "Adventure calls to you. Be open to unexpected opportunities and experiences.",
            "Deep emotions may surface today. Honor your feelings and seek inner wisdom.",
            "Your leadership qualities are highlighted. Others look to you for guidance.",
            "Balance is key today. Find harmony between work and personal life.",
            "Transformation is in the air. Embrace change as a path to growth."
        ]
        
        self.lucky_colors = ["Purple", "Gold", "Silver", "Blue", "Green", "Red", "Orange", "Pink", "Turquoise", "Violet"]
        self.moods = ["Optimistic", "Reflective", "Energetic", "Peaceful", "Creative", "Focused", "Adventurous", "Intuitive"]

    def get_zodiac_sign(self, birth_date: date) -> str:
        month = birth_date.month
        day = birth_date.day
        
        for sign, info in self.zodiac_signs.items():
            dates = info["dates"]
            if sign == "Capricorn":
                # Special case for Capricorn (spans year boundary)
                if (month == 12 and day >= 22) or (month == 1 and day <= 19):
                    return sign
            else:
                start_month, start_day = dates[0]
                end_month, end_day = dates[1]
                
                if (month == start_month and day >= start_day) or (month == end_month and day <= end_day):
                    return sign
        
        return "Aries"  # Default fallback

    def calculate_moon_sign(self, birth_date: date, birth_time: time) -> str:
        # Simplified moon sign calculation based on birth date and time
        # In a real application, this would use precise astronomical calculations
        day_of_year = birth_date.timetuple().tm_yday
        hour = birth_time.hour
        
        # Simple algorithm to distribute moon signs
        moon_index = (day_of_year + hour * 2) % 12
        signs = list(self.zodiac_signs.keys())
        return signs[moon_index]

    def calculate_rising_sign(self, birth_date: date, birth_time: time, birth_place: str) -> str:
        # Simplified rising sign calculation
        # In reality, this requires precise time, location, and astronomical calculations
        hour = birth_time.hour
        place_hash = sum(ord(c) for c in birth_place.lower()) % 12
        
        rising_index = (hour + place_hash) % 12
        signs = list(self.zodiac_signs.keys())
        return signs[rising_index]

    def generate_personality_traits(self, sun_sign: str, moon_sign: str, rising_sign: str) -> List[Dict[str, str]]:
        traits = []
        
        # Sun sign traits (core personality)
        sun_traits = self.zodiac_signs[sun_sign]["traits"]
        traits.append({
            "category": "Core Personality",
            "description": f"Your {sun_sign} sun gives you {sun_traits[0].lower()} and {sun_traits[1].lower()}. You naturally express {sun_traits[2].lower()} in your daily life."
        })
        
        # Moon sign traits (emotional nature)
        moon_traits = self.zodiac_signs[moon_sign]["traits"]
        traits.append({
            "category": "Emotional Nature",
            "description": f"With your {moon_sign} moon, you process emotions through {moon_traits[0].lower()}. Your inner world is colored by {moon_traits[1].lower()}."
        })
        
        # Rising sign traits (outward expression)
        rising_traits = self.zodiac_signs[rising_sign]["traits"]
        traits.append({
            "category": "First Impressions",
            "description": f"Your {rising_sign} rising means others see you as someone with {rising_traits[0].lower()}. You approach new situations with {rising_traits[1].lower()}."
        })
        
        return traits

    def generate_reading(self, name: str, birth_date: date, birth_time: time, birth_place: str) -> Dict[str, Any]:
        # Calculate signs
        sun_sign = self.get_zodiac_sign(birth_date)
        moon_sign = self.calculate_moon_sign(birth_date, birth_time)
        rising_sign = self.calculate_rising_sign(birth_date, birth_time, birth_place)
        
        # Generate personality insights
        personality_traits = self.generate_personality_traits(sun_sign, moon_sign, rising_sign)
        
        # Generate daily prediction
        prediction_message = random.choice(self.daily_predictions)
        lucky_color = random.choice(self.lucky_colors)
        lucky_number = random.randint(1, 99)
        mood = random.choice(self.moods)
        
        # Get compatibility info
        compatibility = self.compatibility_matrix.get(sun_sign, {"compatible": [], "challenging": []})
        
        return {
            "zodiacSign": {
                "name": sun_sign,
                "symbol": self.zodiac_signs[sun_sign]["symbol"],
                "description": self.zodiac_signs[sun_sign]["description"]
            },
            "moonSign": {
                "name": moon_sign,
                "symbol": self.zodiac_signs[moon_sign]["symbol"],
                "description": f"Your emotional nature is influenced by {moon_sign} energy, bringing {self.zodiac_signs[moon_sign]['element'].lower()} element qualities to your inner world."
            },
            "risingSign": {
                "name": rising_sign,
                "symbol": self.zodiac_signs[rising_sign]["symbol"],
                "description": f"You present yourself to the world with {rising_sign} energy, showing {self.zodiac_signs[rising_sign]['quality'].lower()} qualities in your approach to life."
            },
            "personality": {
                "traits": personality_traits
            },
            "dailyPrediction": {
                "message": prediction_message,
                "luckyColor": lucky_color,
                "luckyNumber": lucky_number,
                "mood": mood
            },
            "compatibility": {
                "mostCompatible": compatibility["compatible"],
                "challenging": compatibility["challenging"]
            }
        }

    def answer_question(self, question: str, name: str, birth_date: date, birth_time: time, birth_place: str) -> str:
        # Get user's astrological profile for context
        sun_sign = self.get_zodiac_sign(birth_date)
        moon_sign = self.calculate_moon_sign(birth_date, birth_time)
        
        question_lower = question.lower()
        
        # Relationship questions
        if any(word in question_lower for word in ['love', 'relationship', 'partner', 'marriage', 'dating']):
            compatible_signs = self.compatibility_matrix[sun_sign]["compatible"]
            return f"As a {sun_sign}, you naturally harmonize with {', '.join(compatible_signs[:2])} energies. Your {moon_sign} moon suggests you need emotional {self.zodiac_signs[moon_sign]['element'].lower()} connection. Focus on building relationships that honor both your {sun_sign} nature and your deeper emotional needs. Trust your intuition when it comes to matters of the heart."
        
        # Career questions
        elif any(word in question_lower for word in ['career', 'job', 'work', 'profession', 'business']):
            element = self.zodiac_signs[sun_sign]["element"]
            if element == "Fire":
                return f"Your {sun_sign} fire energy thrives in leadership roles and creative endeavors. Consider careers that allow you to pioneer new ideas and inspire others. Your natural enthusiasm and drive will open doors to success."
            elif element == "Earth":
                return f"With your {sun_sign} earth sign nature, you excel in practical, structured environments. Finance, healthcare, agriculture, or any field requiring attention to detail and reliability would suit you well."
            elif element == "Air":
                return f"Your {sun_sign} air sign qualities make you perfect for communication-based careers. Writing, teaching, technology, or any field involving ideas and networking will fulfill your intellectual needs."
            else:  # Water
                return f"As a {sun_sign} water sign, you're drawn to helping professions. Psychology, counseling, healthcare, or creative arts allow you to use your natural empathy and intuition."
        
        # Future/destiny questions
        elif any(word in question_lower for word in ['future', 'destiny', 'fate', 'what will happen', 'prediction']):
            ruling_planet = self.zodiac_signs[sun_sign]["ruling_planet"]
            return f"The cosmic currents suggest that your {sun_sign} nature, guided by {ruling_planet}, is leading you toward greater self-expression and personal growth. Trust the process of transformation happening in your life. Your {moon_sign} moon indicates that following your emotional wisdom will guide you to your highest path."
        
        # Money/finance questions
        elif any(word in question_lower for word in ['money', 'wealth', 'finance', 'rich', 'prosperity']):
            quality = self.zodiac_signs[sun_sign]["quality"]
            if quality == "Cardinal":
                return f"Your {sun_sign} cardinal energy gives you natural leadership in financial matters. Take initiative in new ventures and trust your ability to create abundance through action and determination."
            elif quality == "Fixed":
                return f"With your {sun_sign} fixed nature, steady, long-term investments and consistent effort will build your wealth. Avoid get-rich-quick schemes and focus on sustainable growth."
            else:  # Mutable
                return f"Your {sun_sign} mutable energy suggests diversifying your income streams. Adaptability and flexibility in financial planning will serve you well. Consider multiple revenue sources."
        
        # Health questions
        elif any(word in question_lower for word in ['health', 'wellness', 'body', 'healing']):
            element = self.zodiac_signs[sun_sign]["element"]
            return f"Your {sun_sign} {element.lower()} sign suggests focusing on {element.lower()}-based wellness practices. Stay connected to activities that ground and energize your {element.lower()} nature. Listen to your body's wisdom and maintain balance in all areas of life."
        
        # Spiritual questions
        elif any(word in question_lower for word in ['spiritual', 'soul', 'purpose', 'meaning', 'enlightenment']):
            return f"Your spiritual path as a {sun_sign} involves embracing your natural {self.zodiac_signs[sun_sign]['element'].lower()} element qualities. Your {moon_sign} moon adds depth to your spiritual journey through {self.zodiac_signs[moon_sign]['element'].lower()} practices. Meditation, nature connection, and following your intuitive guidance will accelerate your spiritual growth."
        
        # General/other questions
        else:
            traits = self.zodiac_signs[sun_sign]["traits"]
            return f"The stars whisper that your {sun_sign} nature holds the key to this question. Draw upon your natural {traits[0].lower()} and {traits[1].lower()} to navigate this situation. Your {moon_sign} moon suggests trusting your emotional intelligence. Remember, you have the cosmic support to overcome any challenge and manifest your desires."
