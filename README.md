# 🏥 Medibot - AI-Powered Medical Assistant

A comprehensive medical chatbot application that provides symptom-based diagnosis, mental health screening, and medication guidance through an intuitive chat interface.

## ✨ Features

- **🔍 Symptom Analysis**: Natural language processing for symptom description and disease prediction
- **🧠 Mental Health Screening**: Comprehensive mental health assessment tools
- **💊 Medication Guidance**: Safe medication advice with allergy and interaction checks
- **💬 Smart Chat Interface**: Context-aware conversations that avoid repetitive questions
- **🎯 Emergency Detection**: Identifies red flags requiring immediate medical attention
- **📱 Responsive Design**: Modern UI built with Next.js and Tailwind CSS

## 🏗️ Architecture

### Backend (Flask)
- **Framework**: Flask with Flask-CORS
- **AI/ML**: Custom disease prediction model
- **Data**: Comprehensive disease knowledge base
- **APIs**: RESTful endpoints for diagnosis and mental health screening

### Frontend (Next.js)
- **Framework**: Next.js 14 with TypeScript
- **UI**: Tailwind CSS with Radix UI components
- **State**: React hooks for chat and dialog management
- **Icons**: Lucide React

## 📁 Project Structure

```
Medibot/
├── backend/                 # Flask backend server
│   ├── app.py              # Main Flask application
│   ├── disease_knowledge.py # Disease database
│   ├── disease_descriptions.py # Disease information
│   └── requirements.txt    # Python dependencies
├── medibot/                # Next.js frontend
│   ├── app/                # App router pages
│   ├── components/         # React components
│   └── package.json        # Node.js dependencies
├── data/                   # Dataset files
├── models/                 # ML model artifacts
├── scripts/                # Data processing scripts
├── frontend_templates/     # Reference frontend templates
└── archive/               # Backup files
```

## 🚀 Quick Start

### Prerequisites
- Python 3.8+ (with conda recommended)
- Node.js 18+
- npm or yarn

### 1. Clone the Repository
```bash
git clone https://github.com/yourusername/medibot.git
cd medibot
```

### 2. Backend Setup
```bash
cd backend
pip install -r requirements.txt
python app.py
```
Backend will run on http://localhost:5000

### 3. Frontend Setup
```bash
cd medibot
npm install
npm run dev
```
Frontend will run on http://localhost:3000

### 4. Access the Application
Open your browser and navigate to http://localhost:3000

## 🔧 Configuration

### Environment Variables
Create a `.env` file in the backend directory:
```env
FLASK_ENV=development
FLASK_DEBUG=True
```

### API Endpoints
- `POST /api/diagnose` - Symptom-based diagnosis
- `GET/POST /api/mental-health-screening` - Mental health assessment
- `GET /api/disease-info` - Disease information lookup

## 🎯 Usage Examples

### Symptom Diagnosis
```
User: "I have a persistent cough and fever for 3 days"
Medibot: Analyzes symptoms → Suggests possible conditions → Provides guidance
```

### Mental Health Screening
```
User: Clicks "Mental Health Screening"
Medibot: Presents questionnaire → Calculates score → Provides recommendations
```

### Medication Queries
```
User: "What can I take for my headache?"
Medibot: Asks about allergies → Checks contraindications → Suggests safe options
```

## 🛡️ Safety Features

- **Red Flag Detection**: Identifies emergency symptoms requiring immediate care
- **Allergy Screening**: Checks for medication allergies before recommendations
- **Disclaimer**: Clear medical disclaimers and professional consultation reminders
- **Data Privacy**: No personal health data stored permanently

## 🧪 Testing

### Backend Tests
```bash
cd backend
python -m pytest tests/
```

### Frontend Tests
```bash
cd medibot
npm test
```

## 📊 Data Sources

- Disease symptom datasets from Kaggle
- Medical knowledge base compilation
- Mental health screening questionnaires (standardized instruments)

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## ⚠️ Medical Disclaimer

**IMPORTANT**: This application is for educational and informational purposes only. It is NOT a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or other qualified health provider with any questions you may have regarding a medical condition.

## 🚀 Deployment

### Production Deployment
1. **Backend**: Deploy Flask app using Gunicorn + Nginx
2. **Frontend**: Deploy Next.js app on Vercel, Netlify, or similar
3. **Database**: Consider migrating to PostgreSQL for production
4. **Security**: Implement proper authentication and rate limiting

### Docker Support (Optional)
```bash
# Build and run with Docker Compose
docker-compose up --build
```

## 📞 Support

- 📧 Email: your.email@example.com
- 🐛 Issues: [GitHub Issues](https://github.com/yourusername/medibot/issues)
- 📚 Documentation: [Wiki](https://github.com/yourusername/medibot/wiki)

## 🙏 Acknowledgments

- Medical datasets from Kaggle community
- UI components from Radix UI
- Icons from Lucide React
- Built with Flask and Next.js

---

**Made with ❤️ for better healthcare accessibility**