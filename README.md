# Groq AI Chatbot

A production-ready full-stack AI chatbot application built with **React.js** on the frontend and **Flask** on the backend, integrated with the **Groq API** for high-speed intelligent responses.

This project demonstrates modern frontend development, REST API integration, responsive UI design, and backend service architecture.

---

## Overview

The application provides users with an interactive chat experience through a clean and responsive interface. Messages are sent from the React frontend to a Flask backend, which communicates with the Groq language model API and returns generated responses in real time.

---

## Key Features

- Real-time AI-powered chat experience  
- Integrated with Groq API for fast inference  
- Responsive and modern user interface  
- Dark / Light theme support  
- Modular React component architecture  
- RESTful Flask backend with CORS support  
- Error handling for API and network failures  
- Clean and scalable project structure  

---

## Technology Stack

### Frontend
- React.js  
- JavaScript (ES6+)  
- CSS3  

### Backend
- Python  
- Flask  
- Flask-CORS  
- Requests  

### AI Integration
- Groq API  

---

## Project Structure

```text
groq-ai-chatbot/
│── frontend/
│   ├── public/
│   ├── src/
│   │   ├── components/
│   │   ├── pages/
│   │   ├── App.jsx
│   │   ├── App.css
│   │   ├── api.js
│   │   └── index.js
│
│── backend/
│   ├── app.py
│   ├── requirements.txt
│   ├── routes/
│   │   └── chat_routes.py
│   └── utils/
│       └── ai_router.py
│
└── README.md


Installation and Setup
Clone the Repository
git clone https://github.com/yourusername/groq-ai-chatbot.gitcd groq-ai-chatbot

Backend Setup
Navigate to backend directory:
cd backend
Install dependencies:
pip install -r requirements.txt
Run Flask server:
python app.py
Backend will run on:
http://localhost:5000

Frontend Setup
Open a new terminal and navigate to frontend:
cd frontend
Install dependencies:
npm install
Start development server:
npm start
Frontend will run on:
http://localhost:3000

API Key Configuration
Open the following file:
backend/utils/ai_router.py
Replace:
GROQ_KEY = "YOUR_GROQ_API_KEY"
with your valid Groq API key.

Application Workflow


User enters a prompt in the React interface


Frontend sends request to Flask backend


Backend calls Groq API


AI-generated response is returned to frontend


Chat UI updates dynamically



Future Enhancements


Persistent chat history


User authentication


Voice input/output


Markdown response rendering


Streaming AI responses


Database integration


Deployment pipeline



Author
Hema Sri
Frontend Developer | Python Developer | Full Stack Enthusiast

License
This project is licensed under the MIT License.
