# CareerAI – AI Powered Career Assistant

CareerAI is an AI-powered web application designed to help students, fresh graduates, and job seekers improve their resumes, explore career opportunities, and prepare for job interviews.

## Features

### 1. AI Resume Analyzer
- Upload resumes in PDF format.
- Supports scanned and text-based resumes.
- AI-powered resume analysis.
- Identifies strengths and missing skills.
- Provides resume improvement suggestions.
- Recommends suitable job roles.

### 2. AI Career Chatbot
- Personalized career guidance.
- Skill development recommendations.
- Career roadmap suggestions.
- AI-powered responses to career-related questions.

### 3. AI Interview Preparation
- Interview question generation.
- Role-based interview preparation.
- Technical and HR interview guidance.

## Technologies Used

- Python
- Flask
- HTML5
- CSS3
- Google Gemini AI
- Google GenAI SDK
- Python Dotenv

## Project Structure

```text
CareerAI/
├── static/
│   └── style.css
├── templates/
│   ├── index.html
│   ├── resume.html
│   ├── chat.html
│   └── interview.html
├── app.py
├── ai_engine.py
├── test_ai.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation and Setup

1. Clone the repository.

2. Create a virtual environment.

```bash
python -m venv venv
```

3. Activate the virtual environment on Windows.

```powershell
.\venv\Scripts\Activate.ps1
```

4. Install the required dependencies.

```bash
pip install -r requirements.txt
```

5. Create a `.env` file in the project directory.

```env
GEMINI_API_KEY=your_api_key_here
```

6. Run the application.

```bash
python app.py
```

7. Open the application in your browser.

```text
http://127.0.0.1:5000
```

## Privacy and Security

- API keys are stored in environment variables.
- Sensitive configuration files are excluded from GitHub.
- Uploaded resumes are sent to Google Gemini AI for analysis.
- Users should remove sensitive personal information before uploading resumes.

## Future Enhancements

- ATS compatibility analysis.
- AI-powered resume builder.
- Mock interview scoring.
- User authentication.
- Personalized learning dashboards.
- Job recommendation system.

## Developer

**Aarya Kulkarni**

Engineering Graduate | AI & Web Development Enthusiast

- GitHub: https://github.com/kulkarniaarya
- LinkedIn: https://www.linkedin.com/in/aarya-kulkarni-4845462b0

## Disclaimer

AI-generated career recommendations are intended for informational and educational purposes.

## Live Demo

Access the live CareerAI application here:

[Launch CareerAI](https://careerai-web.onrender.com)

Hosted on Render Cloud Platform.