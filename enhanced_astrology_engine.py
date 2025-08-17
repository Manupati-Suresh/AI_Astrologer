from datetime import datetime, date
from typing import Dict, List, Any, Tuple, Optional
import random
import math

class EnhancedAstrologyEngine:
    def __init__(self):
        self.zodiac_signs = {
            "Aries": {
                "dates": [(3, 21), (4, 19)],
                "symbol": "♈",
                "element": "Fire",
                "quality": "Cardinal",
                "ruling_planet": "Mars",
                "description": "Bold, pioneering, and energetic. Natural leaders with adventurous spirits.",
                "traits": ["Leadership", "Courage", "Independence", "Impulsiveness"],
                "lucky_colors": ["Red", "Orange", "Scarlet"],
                "lucky_numbers": [1, 8, 17],
                "career_paths": ["Entrepreneur", "Military", "Sports", "Emergency Services"],
                "health_focus": ["Head", "Eyes", "Muscular system"],
                "compatibility": {"high": ["Leo", "Sagittarius"], "medium": ["Gemini", "Aquarius"], "low": ["Cancer", "Capricorn"]}
            },
            "Taurus": {
                "dates": [(4, 20), (5, 20)],
                "symbol": "♉",
                "element": "Earth",
                "quality": "Fixed",
                "ruling_planet": "Venus",
                "description": "Reliable, practical, and devoted. Appreciate beauty and comfort in life.",
                "traits": ["Stability", "Determination", "Sensuality", "Stubbornness"],
                "lucky_colors": ["Green", "Pink", "Earth tones"],
                "lucky_numbers": [2, 6, 9, 12, 24],
                "career_paths": ["Banking", "Agriculture", "Art", "Real Estate"],
                "health_focus": ["Throat", "Neck", "Thyroid"],
                "compatibility": {"high": ["Virgo", "Capricorn"], "medium": ["Cancer", "Pisces"], "low": ["Leo", "Aquarius"]}
            },
            "Gemini": {
                "dates": [(5, 21), (6, 20)],
                "symbol": "♊",
                "element": "Air",
                "quality": "Mutable",
                "ruling_planet": "Mercury",
                "description": "Curious, adaptable, and communicative. Quick wit and love for learning.",
                "traits": ["Communication", "Adaptability", "Intelligence", "Restlessness"],
                "lucky_colors": ["Yellow", "Silver", "Light Blue"],
                "lucky_numbers": [5, 7, 14, 23],
                "career_paths": ["Journalism", "Teaching", "Sales", "Technology"],
                "health_focus": ["Lungs", "Arms", "Nervous system"],
                "compatibility": {"high": ["Libra", "Aquarius"], "medium": ["Aries", "Leo"], "low": ["Virgo", "Pisces"]}
            },
            "Cancer": {
                "dates": [(6, 21), (7, 22)],
                "symbol": "♋",
                "element": "Water",
                "quality": "Cardinal",
                "ruling_planet": "Moon",
                "description": "Nurturing, intuitive, and protective. Deep emotional intelligence.",
                "traits": ["Empathy", "Intuition", "Protection", "Moodiness"],
                "lucky_colors": ["White", "Silver", "Sea Green"],
                "lucky_numbers": [2, 7, 11, 16, 20, 25],
                "career_paths": ["Healthcare", "Social Work", "Hospitality", "Psychology"],
                "health_focus": ["Stomach", "Digestive system", "Breasts"],
                "compatibility": {"high": ["Scorpio", "Pisces"], "medium": ["Taurus", "Virgo"], "low": ["Aries", "Libra"]}
            },
            "Leo": {
                "dates": [(7, 23), (8, 22)],
                "symbol": "♌",
                "element": "Fire",
                "quality": "Fixed",
                "ruling_planet": "Sun",
                "description": "Confident, generous, and dramatic. Natural performers and leaders.",
                "traits": ["Confidence", "Generosity", "Creativity", "Pride"],
                "lucky_colors": ["Gold", "Orange", "Yellow"],
                "lucky_numbers": [1, 3, 10, 19],
                "career_paths": ["Entertainment", "Management", "Politics", "Fashion"],
                "health_focus": ["Heart", "Spine", "Back"],
                "compatibility": {"high": ["Aries", "Sagittarius"], "medium": ["Gemini", "Libra"], "low": ["Taurus", "Scorpio"]}
            },
            "Virgo": {
                "dates": [(8, 23), (9, 22)],
                "symbol": "♍",
                "element": "Earth",
                "quality": "Mutable",
                "ruling_planet": "Mercury",
                "description": "Analytical, practical, and helpful. Perfectionists with attention to detail.",
                "traits": ["Analysis", "Perfectionism", "Service", "Criticism"],
                "lucky_colors": ["Navy Blue", "Grey", "Brown"],
                "lucky_numbers": [3, 15, 20, 27],
                "career_paths": ["Healthcare", "Research", "Accounting", "Engineering"],
                "health_focus": ["Intestines", "Digestive system", "Nervous system"],
                "compatibility": {"high": ["Taurus", "Capricorn"], "medium": ["Cancer", "Scorpio"], "low": ["Gemini", "Sagittarius"]}
            },
            "Libra": {
                "dates": [(9, 23), (10, 22)],
                "symbol": "♎",
                "element": "Air",
                "quality": "Cardinal",
                "ruling_planet": "Venus",
                "description": "Diplomatic, charming, and balanced. Seekers of harmony and beauty.",
                "traits": ["Balance", "Diplomacy", "Charm", "Indecision"],
                "lucky_colors": ["Pink", "Blue", "Pastel shades"],
                "lucky_numbers": [4, 6, 13, 15, 24],
                "career_paths": ["Law", "Diplomacy", "Art", "Public Relations"],
                "health_focus": ["Kidneys", "Lower back", "Skin"],
                "compatibility": {"high": ["Gemini", "Aquarius"], "medium": ["Leo", "Sagittarius"], "low": ["Cancer", "Capricorn"]}
            },
            "Scorpio": {
                "dates": [(10, 23), (11, 21)],
                "symbol": "♏",
                "element": "Water",
                "quality": "Fixed",
                "ruling_planet": "Pluto",
                "description": "Intense, passionate, and mysterious. Deep emotional and spiritual nature.",
                "traits": ["Intensity", "Passion", "Mystery", "Jealousy"],
                "lucky_colors": ["Deep Red", "Black", "Maroon"],
                "lucky_numbers": [4, 13, 18, 22],
                "career_paths": ["Investigation", "Psychology", "Surgery", "Research"],
                "health_focus": ["Reproductive organs", "Bladder", "Colon"],
                "compatibility": {"high": ["Cancer", "Pisces"], "medium": ["Virgo", "Capricorn"], "low": ["Leo", "Aquarius"]}
            },
            "Sagittarius": {
                "dates": [(11, 22), (12, 21)],
                "symbol": "♐",
                "element": "Fire",
                "quality": "Mutable",
                "ruling_planet": "Jupiter",
                "description": "Optimistic, adventurous, and philosophical. Love freedom and exploration.",
                "traits": ["Adventure", "Optimism", "Philosophy", "Restlessness"],
                "lucky_colors": ["Purple", "Turquoise", "Orange"],
                "lucky_numbers": [3, 9, 15, 21, 33],
                "career_paths": ["Travel", "Education", "Publishing", "Sports"],
                "health_focus": ["Hips", "Thighs", "Liver"],
                "compatibility": {"high": ["Aries", "Leo"], "medium": ["Libra", "Aquarius"], "low": ["Virgo", "Pisces"]}
            },
            "Capricorn": {
                "dates": [(12, 22), (1, 19)],
                "symbol": "♑",
                "element": "Earth",
                "quality": "Cardinal",
                "ruling_planet": "Saturn",
                "description": "Ambitious, disciplined, and practical. Natural achievers and organizers.",
                "traits": ["Ambition", "Discipline", "Responsibility", "Pessimism"],
                "lucky_colors": ["Black", "Brown", "Dark Green"],
                "lucky_numbers": [6, 9, 15, 18, 26],
                "career_paths": ["Business", "Government", "Architecture", "Finance"],
                "health_focus": ["Bones", "Joints", "Knees"],
                "compatibility": {"high": ["Taurus", "Virgo"], "medium": ["Scorpio", "Pisces"], "low": ["Aries", "Libra"]}
            },
            "Aquarius": {
                "dates": [(1, 20), (2, 18)],
                "symbol": "♒",
                "element": "Air",
                "quality": "Fixed",
                "ruling_planet": "Uranus",
                "description": "Independent, innovative, and humanitarian. Forward-thinking visionaries.",
                "traits": ["Innovation", "Independence", "Humanitarianism", "Detachment"],
                "lucky_colors": ["Electric Blue", "Silver", "Turquoise"],
                "lucky_numbers": [4, 7, 11, 22, 29],
                "career_paths": ["Technology", "Social Work", "Science", "Aviation"],
                "health_focus": ["Circulatory system", "Ankles", "Calves"],
                "compatibility": {"high": ["Gemini", "Libra"], "medium": ["Aries", "Sagittarius"], "low": ["Taurus", "Scorpio"]}
            },
            "Pisces": {
                "dates": [(2, 19), (3, 20)],
                "symbol": "♓",
                "element": "Water",
                "quality": "Mutable",
                "ruling_planet": "Neptune",
                "description": "Compassionate, artistic, and intuitive. Deep spiritual and emotional nature.",
                "traits": ["Compassion", "Intuition", "Creativity", "Escapism"],
                "lucky_colors": ["Sea Green", "Lavender", "White"],
                "lucky_numbers": [3, 9, 12, 15, 18, 24],
                "career_paths": ["Arts", "Healthcare", "Spirituality", "Marine Biology"],
                "health_focus": ["Feet", "Immune system", "Lymphatic system"],
                "compatibility": {"high": ["Cancer", "Scorpio"], "medium": ["Taurus", "Capricorn"], "low": ["Gemini", "Sagittarius"]}
            }
        }
        
        self.life_path_meanings = {
            1: "The Leader - Independent, pioneering, ambitious",
            2: "The Diplomat - Cooperative, sensitive, peacemaking",
            3: "The Communicator - Creative, expressive, optimistic",
            4: "The Builder - Practical, hardworking, reliable",
            5: "The Explorer - Adventurous, freedom-loving, versatile",
            6: "The Nurturer - Caring, responsible, family-oriented",
            7: "The Seeker - Spiritual, analytical, introspective",
            8: "The Achiever - Ambitious, material success, powerful",
            9: "The Humanitarian - Compassionate, generous, idealistic"
        }

    def calculate_zodiac_sign(self, birth_date: date) -> str:
        """Calculate zodiac sign based on birth date"""
        month, day = birth_date.month, birth_date.day
        
        for sign, data in self.zodiac_signs.items():
            start_month, start_day = data["dates"][0]
            end_month, end_day = data["dates"][1]
            
            if start_month == end_month:
                if start_month == month and start_day <= day <= end_day:
                    return sign
            else:
                if (month == start_month and day >= start_day) or (month == end_month and day <= end_day):
                    return sign
        
        return "Unknown"

    def calculate_life_path_number(self, birth_date: date) -> int:
        """Calculate life path number from birth date"""
        date_str = birth_date.strftime("%Y%m%d")
        total = sum(int(digit) for digit in date_str)
        
        while total > 9:
            total = sum(int(digit) for digit in str(total))
        
        return total

    def get_planetary_positions(self, birth_date: date, birth_time: str, location: str) -> Dict[str, Any]:
        """Simulate planetary positions (simplified calculation)"""
        planets = ["Sun", "Moon", "Mercury", "Venus", "Mars", "Jupiter", "Saturn", "Uranus", "Neptune", "Pluto"]
        positions = {}
        
        # Use birth date and location to create consistent but varied positions
        seed = birth_date.toordinal() + hash(location) % 1000
        random.seed(seed)
        
        for planet in planets:
            # Assign each planet to a zodiac sign
            sign_index = random.randint(0, 11)
            sign = list(self.zodiac_signs.keys())[sign_index]
            degree = random.randint(0, 29)
            positions[planet] = {
                "sign": sign,
                "degree": degree,
                "house": random.randint(1, 12)
            }
        
        return positions

    def generate_comprehensive_reading(self, name: str, birth_date: date, birth_time: str, location: str) -> Dict[str, Any]:
        """Generate comprehensive astrology reading"""
        # Calculate basic signs
        sun_sign = self.calculate_zodiac_sign(birth_date)
        
        # For moon and rising, we'll use a simplified calculation based on time and location
        time_seed = hash(birth_time) % 12
        location_seed = hash(location) % 12
        
        moon_sign = list(self.zodiac_signs.keys())[(list(self.zodiac_signs.keys()).index(sun_sign) + time_seed) % 12]
        rising_sign = list(self.zodiac_signs.keys())[(list(self.zodiac_signs.keys()).index(sun_sign) + location_seed) % 12]
        
        # Life path number
        life_path = self.calculate_life_path_number(birth_date)
        
        # Planetary positions
        planetary_positions = self.get_planetary_positions(birth_date, birth_time, location)
        
        # Generate personality analysis
        personality = self.generate_personality_analysis(sun_sign, moon_sign, rising_sign)
        
        # Generate predictions
        predictions = self.generate_daily_predictions(sun_sign)
        
        # Compatibility analysis
        compatibility = self.generate_compatibility_analysis(sun_sign)
        
        # Career guidance
        career_guidance = self.generate_career_guidance(sun_sign, life_path)
        
        # Health insights
        health_insights = self.generate_health_insights(sun_sign)
        
        return {
            "name": name,
            "birth_info": {
                "date": birth_date.strftime("%Y-%m-%d"),
                "time": birth_time,
                "location": location
            },
            "zodiac_profile": {
                "sun_sign": sun_sign,
                "moon_sign": moon_sign,
                "rising_sign": rising_sign,
                "life_path_number": life_path,
                "life_path_meaning": self.life_path_meanings.get(life_path, "Unknown")
            },
            "planetary_positions": planetary_positions,
            "personality_analysis": personality,
            "daily_predictions": predictions,
            "compatibility": compatibility,
            "career_guidance": career_guidance,
            "health_insights": health_insights,
            "lucky_elements": self.zodiac_signs[sun_sign]["lucky_colors"] + [str(n) for n in self.zodiac_signs[sun_sign]["lucky_numbers"]]
        }

    def generate_personality_analysis(self, sun_sign: str, moon_sign: str, rising_sign: str) -> Dict[str, Any]:
        """Generate detailed personality analysis"""
        sun_data = self.zodiac_signs[sun_sign]
        moon_data = self.zodiac_signs[moon_sign]
        rising_data = self.zodiac_signs[rising_sign]
        
        return {
            "core_personality": {
                "description": f"Your Sun in {sun_sign} reveals your core identity: {sun_data['description']}",
                "strengths": sun_data["traits"][:2],
                "challenges": sun_data["traits"][2:]
            },
            "emotional_nature": {
                "description": f"Your Moon in {moon_sign} shows your emotional nature: {moon_data['description']}",
                "emotional_traits": moon_data["traits"]
            },
            "outer_personality": {
                "description": f"Your Rising sign in {rising_sign} influences how others see you: {rising_data['description']}",
                "first_impression": rising_data["traits"][:2]
            },
            "element_balance": {
                "sun_element": sun_data["element"],
                "moon_element": moon_data["element"],
                "rising_element": rising_data["element"]
            }
        }

    def generate_daily_predictions(self, sun_sign: str) -> Dict[str, str]:
        """Generate daily predictions"""
        predictions = {
            "general": f"Today brings opportunities for {sun_sign} to embrace their natural {self.zodiac_signs[sun_sign]['traits'][0].lower()} abilities.",
            "love": "Venus influences suggest focusing on communication and understanding in relationships.",
            "career": f"Your {self.zodiac_signs[sun_sign]['element'].lower()} energy supports professional growth today.",
            "health": f"Pay attention to your {', '.join(self.zodiac_signs[sun_sign]['health_focus']).lower()} today.",
            "lucky_color": random.choice(self.zodiac_signs[sun_sign]["lucky_colors"]),
            "lucky_number": random.choice(self.zodiac_signs[sun_sign]["lucky_numbers"])
        }
        return predictions

    def generate_compatibility_analysis(self, sun_sign: str) -> Dict[str, List[str]]:
        """Generate compatibility analysis"""
        return self.zodiac_signs[sun_sign]["compatibility"]

    def generate_career_guidance(self, sun_sign: str, life_path: int) -> Dict[str, Any]:
        """Generate career guidance"""
        sign_careers = self.zodiac_signs[sun_sign]["career_paths"]
        life_path_guidance = self.life_path_meanings[life_path]
        
        return {
            "recommended_fields": sign_careers,
            "life_path_influence": life_path_guidance,
            "key_strengths": self.zodiac_signs[sun_sign]["traits"][:2],
            "development_areas": self.zodiac_signs[sun_sign]["traits"][2:]
        }

    def generate_health_insights(self, sun_sign: str) -> Dict[str, Any]:
        """Generate health insights"""
        return {
            "focus_areas": self.zodiac_signs[sun_sign]["health_focus"],
            "element_influence": f"As a {self.zodiac_signs[sun_sign]['element']} sign, focus on balance and moderation.",
            "wellness_tips": [
                f"Pay special attention to your {', '.join(self.zodiac_signs[sun_sign]['health_focus']).lower()}",
                f"Incorporate {self.zodiac_signs[sun_sign]['element'].lower()}-based activities for balance"
            ]
        }

    def answer_question(self, question: str, user_profile: Dict[str, Any]) -> str:
        """Answer astrology-related questions using user profile"""
        question_lower = question.lower()
        sun_sign = user_profile.get("zodiac_profile", {}).get("sun_sign", "")
        
        if not sun_sign:
            return "I need your birth details to provide a personalized answer. Please complete your astrology reading first."
        
        sign_data = self.zodiac_signs.get(sun_sign, {})
        
        # Love and relationships
        if any(word in question_lower for word in ["love", "relationship", "romance", "partner", "dating"]):
            compatibility = sign_data.get("compatibility", {})
            high_compat = ", ".join(compatibility.get("high", []))
            return f"As a {sun_sign}, you're most compatible with {high_compat}. Your {sign_data.get('traits', [''])[0].lower()} nature attracts partners who appreciate authenticity. Focus on communication and understanding your partner's emotional needs."
        
        # Career and money
        elif any(word in question_lower for word in ["career", "job", "work", "money", "finance", "success"]):
            careers = ", ".join(sign_data.get("career_paths", []))
            return f"Your {sun_sign} energy is well-suited for careers in {careers}. Your natural {sign_data.get('traits', [''])[0].lower()} abilities will serve you well. Focus on leveraging your {sign_data.get('element', '').lower()} element strengths."
        
        # Health and wellness
        elif any(word in question_lower for word in ["health", "wellness", "body", "fitness", "diet"]):
            health_areas = ", ".join(sign_data.get("health_focus", []))
            return f"As a {sun_sign}, pay special attention to your {health_areas.lower()}. Your {sign_data.get('element', '')} element suggests focusing on balance and moderation in your wellness routine."
        
        # Spiritual and personal growth
        elif any(word in question_lower for word in ["spiritual", "growth", "purpose", "meaning", "meditation"]):
            life_path = user_profile.get("zodiac_profile", {}).get("life_path_number", 1)
            life_path_meaning = self.life_path_meanings.get(life_path, "")
            return f"Your spiritual journey as a {sun_sign} with Life Path {life_path} ({life_path_meaning}) suggests focusing on developing your {sign_data.get('traits', [''])[0].lower()} nature while working on balancing your {sign_data.get('traits', [''])[-1].lower()} tendencies."
        
        # General guidance
        else:
            return f"As a {sun_sign}, your {sign_data.get('element', '')} energy and {sign_data.get('quality', '')} quality give you unique strengths. Your natural {sign_data.get('traits', [''])[0].lower()} abilities will guide you through challenges. Trust your {sun_sign} intuition and embrace your authentic self."
