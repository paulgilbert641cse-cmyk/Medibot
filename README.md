# 🏥 Medibot - AI-Powered Medical Assistant

An AI-powered medical chatbot that provides **symptom-based guidance, mental health screening, and medication recommendations** through an interactive chat interface.

The project combines a **Python Flask backend with a Next.js frontend** to deliver a responsive and intelligent medical assistant experience.

---
Demo

<img width="1915" height="921" alt="image" src="https://github.com/user-attachments/assets/88fbc2d9-937f-4af6-af36-dbeaa138048c" />

---
# ✨ Features

🔍 **Symptom Analysis**
Users can describe symptoms in natural language and receive possible condition suggestions.

🧠 **Mental Health Screening**
Includes questionnaires and screening tools for basic mental health assessment.

💊 **Medication Guidance**
Provides general medication suggestions while checking for allergies or contraindications.

💬 **Interactive Chat Interface**
Modern chat UI that maintains conversation context.

🚨 **Emergency Detection**
Identifies potential emergency symptoms and advises seeking professional care.

📱 **Responsive UI**
Frontend built using **Next.js and Tailwind CSS** for a modern user experience.

---

# 🏗️ Architecture

## Backend (Flask)

Technologies used:

* Python
* Flask
* Flask-CORS
* Scikit-learn
* Pandas
* NumPy

Responsibilities:

* Symptom analysis
* Disease prediction
* Mental health assessment
* API endpoints for the frontend

---

## Frontend (Next.js)

Technologies used:

* Next.js
* TypeScript
* Tailwind CSS
* React Hooks

Features:

* Chat interface
* Dialog management
* Responsive design
* Interactive user experience

---

# 📁 Project Structure

```
Medibot
│
├── backend/                # Flask backend server
│   ├── app.py              # Main backend application
│   ├── disease_knowledge.py
│   ├── disease_descriptions.py
│   └── requirements.txt
│
├── medibot/                # Next.js frontend
│   ├── app/
│   ├── components/
│   └── package.json
│
├── data/                   # Dataset files
├── scripts/                # Data processing scripts
├── frontend_templates/     # UI reference templates
└── README.md
```

---

# 🚀 How to Run the Project

## 1️⃣ Clone the Repository

```
git clone https://github.com/paulgilbert641cse-cmyk/Medibot.git
cd Medibot
```

---

# 2️⃣ Run the Backend

```
cd backend
pip install -r requirements.txt
python app.py
```

Backend will run at:

```
http://localhost:5000
```

---

# 3️⃣ Run the Frontend

Open another terminal and run:

```
cd medibot
npm install
npm run dev
```

Frontend will run at:

```
http://localhost:3000
```

---

# 4️⃣ Open the Application

Open your browser and visit:

```
http://localhost:3000
```

---

# 🎯 Usage Examples

### Symptom Diagnosis

User:
"I have a persistent cough and fever"

Medibot:
Analyzes symptoms and suggests possible conditions.

---

### Mental Health Screening

User selects **Mental Health Screening**

Medibot provides questionnaires and recommendations.

---

### Medication Queries

User:
"What can I take for my headache?"

Medibot provides general guidance and safety checks.

---

# 🛡️ Safety Features

* Emergency symptom detection
* Allergy checks for medication suggestions
* Medical disclaimer reminders
* No permanent storage of personal health data

---

# 🧪 Testing

Backend testing:

```
cd backend
pytest
```

Frontend testing:

```
cd medibot
npm test
```

---

# ⚠️ Medical Disclaimer

This application is **for educational purposes only** and should not be considered medical advice.

Always consult a qualified healthcare professional for diagnosis and treatment.

---

# 👨‍💻 Author

Paul Gilbert

GitHub:
https://github.com/paulgilbert641cse-cmyk

Collaborators:
Pooja Anantharaman
