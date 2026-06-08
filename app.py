from flask import Flask, render_template, request
import PyPDF2
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

app = Flask(__name__)

SKILLS_DB = [
    "python", "java", "c++", "html", "css", "javascript",
    "flask", "django", "react", "node", "sql", "mongodb",
    "machine learning", "deep learning", "ai", "git"
]

def extract_text(pdf_file):
    reader = PyPDF2.PdfReader(pdf_file)
    text = ""
    for page in reader.pages:
        if page.extract_text():
            text += page.extract_text().lower()
    return text

def extract_skills(text):
    found = []
    for skill in SKILLS_DB:
        if re.search(r"\b" + re.escape(skill) + r"\b", text):
            found.append(skill)
    return found

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/analyze", methods=["POST"])
def analyze():
    resume = request.files["resume"]
    job_desc = request.form["jobdesc"].lower()

    resume_text = extract_text(resume)

    # AI SCORE
    tfidf = TfidfVectorizer(stop_words="english")
    matrix = tfidf.fit_transform([resume_text, job_desc])
    score = cosine_similarity(matrix[0:1], matrix[1:2])[0][0]
    score = round(score * 100, 2)

    # SKILLS
    resume_skills = extract_skills(resume_text)
    job_skills = extract_skills(job_desc)

    matched = list(set(resume_skills) & set(job_skills))
    missing = list(set(job_skills) - set(resume_skills))

    # ATS breakdown
    score_breakdown = {
        "keyword_match": min(len(matched) * 10, 50),
        "semantic_match": round(score * 0.5, 2),
        "skill_match": min(len(resume_skills) * 5, 50)
    }

    return render_template(
        "result.html",
        score=score,
        matched_skills=matched,
        missing_skills=missing,
        breakdown=score_breakdown
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)