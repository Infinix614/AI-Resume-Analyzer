🔥 LIVE DEMO: https://ai-resume-analyzer-7v5c.onrender.com/
# 🚀 AI Resume Analyzer

An AI-powered web application that analyzes resumes against job descriptions using Natural Language Processing (NLP) and provides an ATS-style match score along with skill gap analysis.

---

## 📌 Features

- 📄 Upload Resume (PDF format)
- 🧠 AI-based similarity scoring using TF-IDF + Cosine Similarity
- 🔍 Skill extraction from resume and job description
- 📊 Matched skills and missing skills detection
- 🎨 Clean and responsive UI dashboard

---

## 🧠 How It Works

1. User uploads resume (PDF)
2. User pastes job description
3. System extracts text from resume
4. NLP model compares both texts
5. System generates:
   - Match percentage
   - Matched skills
   - Missing skills

---

## 🛠️ Tech Stack

- Python 🐍
- Flask 🌐
- Scikit-learn 🤖
- PyPDF2 📄
- HTML, CSS 🎨

---

## 📂 Project Structure
AI-Resume-Analyzer/
│
├── app.py
├── templates/
│ ├── index.html
│ └── result.html
│
├── static/
│ └── style.css
│
└── README.md

---

## 🚀 How to Run Locally

```bash
pip install flask scikit-learn PyPDF2

python app.py

Then open: 
http://127.0.0.1:5000

🔮 Future Improvements
Skill-based ranking system
Downloadable PDF report
User authentication system
Cloud deployment (Render / AWS)
Advanced NLP using spaCy / transformer models

Author

Tanish Mahajan
B.Tech Computer Science Student
Aspiring Software Developer

⭐ Show Support

If you like this project, give it a ⭐ on GitHub and connect on LinkedIn!
