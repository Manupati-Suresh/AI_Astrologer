import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime, date
import json
from enhanced_astrology_engine import EnhancedAstrologyEngine

# Page configuration
st.set_page_config(
    page_title="🌟 AI Astrologer - Cosmic Insights",
    page_icon="🌟",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for cosmic theme
st.markdown("""
<style>
    .main {
        background: linear-gradient(135deg, #1e3c72, #2a5298, #1a1a2e);
        color: white;
    }
    
    .stApp {
        background: linear-gradient(135deg, #0f0f23, #16213e, #1a1a2e);
    }
    
    .cosmic-header {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 15px;
        text-align: center;
        margin-bottom: 2rem;
        box-shadow: 0 8px 32px 0 rgba(31, 38, 135, 0.37);
    }
    
    .cosmic-card {
        background: rgba(255, 255, 255, 0.1);
        backdrop-filter: blur(10px);
        border-radius: 15px;
        padding: 1.5rem;
        margin: 1rem 0;
        border: 1px solid rgba(255, 255, 255, 0.2);
        box-shadow: 0 8px 32px 0 rgba(31, 38, 135, 0.37);
    }
    
    .zodiac-symbol {
        font-size: 3rem;
        text-align: center;
        margin: 1rem 0;
    }
    
    .metric-card {
        background: linear-gradient(135deg, #667eea, #764ba2);
        padding: 1rem;
        border-radius: 10px;
        text-align: center;
        color: white;
        margin: 0.5rem;
    }
</style>
""", unsafe_allow_html=True)

# Initialize the astrology engine
@st.cache_resource
def load_astrology_engine():
    return EnhancedAstrologyEngine()

engine = load_astrology_engine()

# Initialize session state
if 'user_profile' not in st.session_state:
    st.session_state.user_profile = None
if 'reading_complete' not in st.session_state:
    st.session_state.reading_complete = False

def main():
    # Header
    st.markdown("""
    <div class="cosmic-header">
        <h1>🌟 AI Astrologer - Cosmic Insights</h1>
        <p>Discover the secrets of the universe through personalized astrology</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Navigation
    tab1, tab2, tab3, tab4 = st.tabs(["🏠 Home", "🌙 Birth Chart", "🔮 Oracle Q&A", "📊 Analytics"])
    
    with tab1:
        home_page()
    
    with tab2:
        birth_chart_page()
    
    with tab3:
        oracle_page()
    
    with tab4:
        analytics_page()

def home_page():
    st.markdown("## Welcome to Your Cosmic Journey")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("""
        <div class="cosmic-card">
            <h3>🌟 Get Your Personal Reading</h3>
            <p>Enter your birth details to unlock the secrets of your cosmic blueprint</p>
        </div>
        """, unsafe_allow_html=True)
        
        # Birth details form
        with st.form("birth_details"):
            name = st.text_input("Full Name", placeholder="Enter your full name")
            
            col_date, col_time = st.columns(2)
            with col_date:
                birth_date = st.date_input("Birth Date", value=date(1990, 1, 1))
            with col_time:
                birth_time = st.time_input("Birth Time", value=datetime.now().time())
            
            location = st.text_input("Birth Location", placeholder="City, Country")
            
            submitted = st.form_submit_button("✨ Generate Reading", use_container_width=True)
            
            if submitted and name and birth_date and location:
                with st.spinner("🌟 Consulting the cosmic energies..."):
                    try:
                        birth_time_str = birth_time.strftime("%H:%M")
                        user_profile = engine.generate_comprehensive_reading(
                            name, birth_date, birth_time_str, location
                        )
                        st.session_state.user_profile = user_profile
                        st.session_state.reading_complete = True
                        st.success("✨ Your cosmic reading is ready!")
                        st.rerun()
                    except Exception as e:
                        st.error(f"Error generating reading: {str(e)}")
    
    with col2:
        st.markdown("""
        <div class="cosmic-card">
            <h4>🔮 Features</h4>
            <ul>
                <li>🌙 Complete Birth Chart Analysis</li>
                <li>🌟 Personality Insights</li>
                <li>💫 Daily Predictions</li>
                <li>💕 Compatibility Analysis</li>
                <li>🎯 Career Guidance</li>
                <li>🏥 Health Insights</li>
                <li>📊 Interactive Visualizations</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    
    # Display reading if available
    if st.session_state.reading_complete and st.session_state.user_profile:
        display_reading_summary()

def display_reading_summary():
    """Display a summary of the astrology reading"""
    profile = st.session_state.user_profile
    zodiac = profile['zodiac_profile']
    
    st.markdown("---")
    st.markdown("## ✨ Your Cosmic Profile")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown(f"""
        <div class="metric-card">
            <div class="zodiac-symbol">{engine.zodiac_signs[zodiac['sun_sign']]['symbol']}</div>
            <h4>Sun Sign</h4>
            <p>{zodiac['sun_sign']}</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown(f"""
        <div class="metric-card">
            <div class="zodiac-symbol">{engine.zodiac_signs[zodiac['moon_sign']]['symbol']}</div>
            <h4>Moon Sign</h4>
            <p>{zodiac['moon_sign']}</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown(f"""
        <div class="metric-card">
            <div class="zodiac-symbol">{engine.zodiac_signs[zodiac['rising_sign']]['symbol']}</div>
            <h4>Rising Sign</h4>
            <p>{zodiac['rising_sign']}</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col4:
        st.markdown(f"""
        <div class="metric-card">
            <div class="zodiac-symbol">{zodiac['life_path_number']}</div>
            <h4>Life Path</h4>
            <p>Number {zodiac['life_path_number']}</p>
        </div>
        """, unsafe_allow_html=True)
    
    # Personality insights
    personality = profile['personality_analysis']
    st.markdown("""
    <div class="cosmic-card">
        <h3>🌟 Core Personality</h3>
    </div>
    """, unsafe_allow_html=True)
    
    st.write(personality['core_personality']['description'])
    
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("**Strengths:**")
        for strength in personality['core_personality']['strengths']:
            st.write(f"• {strength}")
    
    with col2:
        st.markdown("**Growth Areas:**")
        for challenge in personality['core_personality']['challenges']:
            st.write(f"• {challenge}")

def birth_chart_page():
    if not st.session_state.reading_complete:
        st.warning("Please complete your birth details on the Home page first.")
        return
    
    profile = st.session_state.user_profile
    st.markdown("## 🌙 Your Birth Chart")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("### Birth Chart Overview")
        st.write("Your personalized birth chart reveals the cosmic influences at the moment of your birth.")
        
        # Display zodiac wheel as text representation
        st.markdown("### Zodiac Wheel")
        zodiac_signs = list(engine.zodiac_signs.keys())
        for i, sign in enumerate(zodiac_signs):
            symbol = engine.zodiac_signs[sign]['symbol']
            element = engine.zodiac_signs[sign]['element']
            st.write(f"{symbol} **{sign}** ({element})")
    
    with col2:
        st.markdown("### Planetary Positions")
        for planet, position in profile['planetary_positions'].items():
            st.write(f"**{planet}:** {position['sign']} ({position['degree']}°)")
    
    # Element analysis
    st.markdown("### Element Balance")
    elements = profile['personality_analysis']['element_balance']
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Sun Element", elements['sun_element'])
    with col2:
        st.metric("Moon Element", elements['moon_element'])
    with col3:
        st.metric("Rising Element", elements['rising_element'])

def oracle_page():
    st.markdown("## 🔮 Oracle Q&A")
    st.markdown("Ask the cosmic oracle any question about your life, love, career, or spiritual journey.")
    
    if not st.session_state.reading_complete:
        st.warning("Please complete your birth details on the Home page for personalized answers.")
    
    question = st.text_area("What would you like to know?", placeholder="Ask about love, career, health, spirituality, or any life question...")
    
    if st.button("🔮 Consult the Oracle", use_container_width=True):
        if question:
            with st.spinner("🌟 The oracle is consulting the stars..."):
                if st.session_state.user_profile:
                    answer = engine.answer_question(question, st.session_state.user_profile)
                else:
                    answer = "The stars whisper that you should first share your birth details for a more personalized reading. However, I sense that your question carries deep meaning. Trust your intuition and look for signs in your daily life."
                
                st.markdown(f"""
                <div class="cosmic-card">
                    <h4>🌟 Oracle's Wisdom</h4>
                    <p>{answer}</p>
                </div>
                """, unsafe_allow_html=True)
        else:
            st.error("Please enter a question.")
    
    # Display recent predictions if available
    if st.session_state.user_profile:
        st.markdown("---")
        st.markdown("### 🌟 Today's Cosmic Guidance")
        
        predictions = st.session_state.user_profile['daily_predictions']
        
        col1, col2 = st.columns(2)
        with col1:
            st.markdown(f"""
            <div class="cosmic-card">
                <h4>💫 General</h4>
                <p>{predictions['general']}</p>
            </div>
            """, unsafe_allow_html=True)
            
            st.markdown(f"""
            <div class="cosmic-card">
                <h4>💼 Career</h4>
                <p>{predictions['career']}</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            st.markdown(f"""
            <div class="cosmic-card">
                <h4>💕 Love</h4>
                <p>{predictions['love']}</p>
            </div>
            """, unsafe_allow_html=True)
            
            st.markdown(f"""
            <div class="cosmic-card">
                <h4>🏥 Health</h4>
                <p>{predictions['health']}</p>
            </div>
            """, unsafe_allow_html=True)
        
        col3, col4 = st.columns(2)
        with col3:
            st.markdown(f"""
            <div class="metric-card">
                <h4>🎨 Lucky Color</h4>
                <p>{predictions['lucky_color']}</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col4:
            st.markdown(f"""
            <div class="metric-card">
                <h4>🔢 Lucky Number</h4>
                <p>{predictions['lucky_number']}</p>
            </div>
            """, unsafe_allow_html=True)

def analytics_page():
    if not st.session_state.reading_complete:
        st.warning("Please complete your birth details on the Home page first.")
        return
    
    profile = st.session_state.user_profile
    st.markdown("## 📊 Cosmic Analytics")
    
    # Compatibility analysis
    st.markdown("### 💕 Zodiac Compatibility")
    compatibility = profile['compatibility']
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown("**High Compatibility:**")
        for sign in compatibility['high']:
            st.write(f"• {sign} {engine.zodiac_signs[sign]['symbol']}")
    
    with col2:
        st.markdown("**Medium Compatibility:**")
        for sign in compatibility['medium']:
            st.write(f"• {sign} {engine.zodiac_signs[sign]['symbol']}")
    
    with col3:
        st.markdown("**Low Compatibility:**")
        for sign in compatibility['low']:
            st.write(f"• {sign} {engine.zodiac_signs[sign]['symbol']}")
    
    # Career analysis
    st.markdown("### 🎯 Career Insights")
    career = profile['career_guidance']
    
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("**Recommended Career Fields:**")
        for field in career['recommended_fields']:
            st.write(f"• {field}")
    
    with col2:
        st.markdown("**Key Strengths:**")
        for strength in career['key_strengths']:
            st.write(f"• {strength}")
    
    # Health insights
    st.markdown("### 🏥 Health & Wellness")
    health = profile['health_insights']
    
    st.markdown("**Focus Areas:**")
    for area in health['focus_areas']:
        st.write(f"• {area}")
    
    st.markdown("**Wellness Tips:**")
    for tip in health['wellness_tips']:
        st.write(f"• {tip}")
    
    # Lucky elements
    st.markdown("### 🍀 Your Lucky Elements")
    lucky_elements = profile['lucky_elements']
    
    # Create a display of lucky elements
    elements_text = " • ".join(lucky_elements)
    st.markdown(f"""
    <div class="cosmic-card">
        <h4>✨ Lucky Colors & Numbers</h4>
        <p style="font-size: 18px; text-align: center;">{elements_text}</p>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()
