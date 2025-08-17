# 🌟 AI Astrologer - Cosmic Insights

A comprehensive, production-ready Streamlit application that provides personalized astrology readings, birth chart analysis, and cosmic insights through an intuitive, modern interface.

## ✨ Features

### 🌙 Core Astrology Features
- **Complete Birth Chart Analysis** - Sun, Moon, and Rising sign calculations
- **Planetary Positions** - Detailed planetary placements and houses
- **Life Path Number** - Numerological insights based on birth date
- **Personality Analysis** - In-depth character traits and tendencies
- **Daily Predictions** - Personalized cosmic guidance for love, career, and health
- **Compatibility Analysis** - Zodiac relationship compatibility insights
- **Career Guidance** - Astrologically-informed career recommendations
- **Health Insights** - Wellness guidance based on zodiac profile

### 🎨 Interactive Visualizations
- **Birth Chart Wheel** - Interactive zodiac wheel with planetary positions
- **Personality Radar Chart** - Visual representation of character traits
- **Compatibility Charts** - Bar charts showing zodiac compatibility scores
- **Element Balance** - Pie charts showing elemental distribution

### 📱 Modern UI/UX
- **Cosmic Theme** - Beautiful gradient backgrounds and cosmic styling
- **Responsive Design** - Works perfectly on desktop and mobile devices
- **Navigation Menu** - Easy-to-use horizontal navigation
- **Interactive Cards** - Glassmorphism design elements
- **Loading Animations** - Smooth user experience with cosmic-themed loading states

### 📊 Advanced Features
- **PDF Report Generation** - Comprehensive downloadable astrology reports
- **Social Sharing** - Generate shareable reading summaries
- **Session Management** - Persistent user data across sessions
- **Location Services** - Automatic timezone and coordinate detection
- **Analytics Dashboard** - Detailed insights and visualizations
- **Oracle Q&A System** - AI-powered answers to astrology questions

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Installation

1. **Clone the repository:**
```bash
git clone <repository-url>
cd astrology_project
```

2. **Install dependencies:**
```bash
pip install -r requirements.txt
```

3. **Run the Streamlit app:**
```bash
streamlit run streamlit_app.py
```

4. **Open your browser:**
Navigate to `http://localhost:8501` to access the application.

## 📁 Project Structure

```
astrology_project/
├── streamlit_app.py              # Main Streamlit application
├── enhanced_astrology_engine.py  # Enhanced astrology calculation engine
├── requirements.txt              # Python dependencies
├── .streamlit/
│   └── config.toml              # Streamlit configuration
├── backend/                     # Legacy FastAPI backend (optional)
│   ├── main.py
│   ├── astrology_engine.py
│   └── requirements.txt
├── src/                         # Legacy React frontend (optional)
│   ├── components/
│   ├── App.jsx
│   └── ...
├── README.md
└── .gitignore
```

## 🛠️ Technology Stack

### Core Technologies
- **Streamlit** - Web application framework
- **Python 3.8+** - Backend programming language
- **Plotly** - Interactive data visualizations
- **Pandas & NumPy** - Data manipulation and analysis

### Visualization & UI
- **Plotly Express** - Statistical charts and graphs
- **Streamlit Option Menu** - Navigation components
- **Custom CSS** - Cosmic theme and styling

### Location & Time Services
- **Geopy** - Location geocoding and services
- **TimezoneFinder** - Timezone detection
- **PyTZ** - Timezone handling
- **Python-dateutil** - Date parsing and manipulation

### Export & Reporting
- **ReportLab** - PDF generation
- **FPDF2** - Alternative PDF creation
- **Pillow** - Image processing

## 🎯 Usage Guide

### 1. Getting Your Reading
1. Navigate to the **Home** page
2. Enter your full name, birth date, birth time, and location
3. Click "✨ Generate Reading" to create your personalized profile
4. View your cosmic profile summary with Sun, Moon, Rising signs, and Life Path number

### 2. Exploring Your Birth Chart
1. Go to the **Birth Chart** page
2. View your interactive birth chart wheel with planetary positions
3. Explore your personality radar chart
4. Analyze your elemental balance

### 3. Oracle Q&A
1. Visit the **Oracle Q&A** page
2. Ask questions about love, career, health, or spirituality
3. Receive personalized answers based on your astrological profile
4. View today's cosmic guidance and predictions

### 4. Analytics Dashboard
1. Access the **Analytics** page
2. View detailed compatibility charts
3. Explore career insights and recommendations
4. Review health and wellness guidance
5. Discover your lucky elements

### 5. Generate Reports
1. Go to the **Reports** page
2. Generate comprehensive PDF reports
3. Download your personalized astrology report
4. Share reading summaries on social media

## 🔧 Configuration

### Streamlit Configuration
The app includes a `.streamlit/config.toml` file with:
- Cosmic color theme
- Server settings for deployment
- Security configurations

### Environment Variables
For production deployment, consider setting:
- `STREAMLIT_SERVER_PORT` - Server port (default: 8501)
- `STREAMLIT_SERVER_HEADLESS` - Headless mode (default: true)

## 🌐 Deployment

### Local Development
```bash
streamlit run streamlit_app.py
```

### Streamlit Cloud
1. Push your code to GitHub
2. Connect your repository to Streamlit Cloud
3. Deploy with one click

### Docker Deployment
```dockerfile
FROM python:3.9-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

EXPOSE 8501

CMD ["streamlit", "run", "streamlit_app.py", "--server.port=8501", "--server.address=0.0.0.0"]
```

### Heroku Deployment
1. Create a `Procfile`:
```
web: streamlit run streamlit_app.py --server.port=$PORT --server.address=0.0.0.0
```

2. Deploy to Heroku:
```bash
heroku create your-app-name
git push heroku main
```

## 🎨 Customization

### Themes
Modify `.streamlit/config.toml` to customize colors:
```toml
[theme]
primaryColor = "#667eea"
backgroundColor = "#0f0f23"
secondaryBackgroundColor = "#1a1a2e"
textColor = "#ffffff"
```

### Adding New Features
1. **New Astrology Calculations**: Extend `EnhancedAstrologyEngine` class
2. **Additional Visualizations**: Add new Plotly charts in `streamlit_app.py`
3. **Custom Pages**: Create new page functions and add to navigation menu

## 🔒 Security & Privacy

- No user data is stored permanently
- Location data is processed locally
- PDF reports are generated client-side
- Session data is cleared on browser close

## 🐛 Troubleshooting

### Common Issues

**Import Errors:**
```bash
pip install --upgrade -r requirements.txt
```

**Location Service Issues:**
- Ensure internet connection for geocoding
- Try different location formats (e.g., "New York, NY, USA")

**PDF Generation Issues:**
- Verify ReportLab installation
- Check write permissions for temporary files

**Visualization Problems:**
- Update Plotly to latest version
- Clear browser cache

## 📈 Performance Optimization

The app includes several performance optimizations:
- **Caching**: `@st.cache_resource` for astrology engine initialization
- **Lazy Loading**: Components load only when needed
- **Efficient Calculations**: Optimized zodiac and planetary calculations
- **Session State**: Prevents unnecessary recalculations

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- Astrology calculations based on traditional Western astrology
- UI inspiration from modern cosmic and space themes
- Visualization powered by Plotly and Streamlit
- Location services provided by Geopy and TimezoneFinder

## 📞 Support

For support, questions, or feature requests:
- Create an issue on GitHub
- Contact the development team
- Check the documentation for common solutions

---

**✨ Experience the magic of the cosmos with AI Astrologer - where technology meets ancient wisdom! 🌟**
