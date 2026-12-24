# ATS Resume Scorer

An AI-powered Applicant Tracking System (ATS) Resume Scorer that analyzes resumes, evaluates their compatibility with job descriptions, and provides actionable feedback to improve resume quality.

## 🚀 Project Overview

This project aims to help job seekers understand how well their resumes align with job requirements and identify areas for improvement.

## ✨ Planned Features

- Resume parsing and text extraction
- ATS compatibility scoring
- Job description and resume matching
- Keyword match analysis
- Skill gap identification
- Resume improvement suggestions
- Detailed analysis reports

## 🛠️ Tech Stack

- **Backend:** Python, FastAPI
- **Data Validation:** Pydantic
- **AI/LLM:** GenAI integration (planned)
- **Frontend:** Planned
- **Database:** Planned

## 📁 Project Structure

```text
backend/
├── api/
│   └── routes.py
├── core/
│   └── config.py
├── database/
├── models/
│   └── schemas.py
├── services/
├── utils/
│   └── file_utils.py
├── main.py
└── .env

frontend/
requirements.txt
README.md
```

## ⚙️ Setup Instructions

### 1. Clone the repository

```bash
git clone https://github.com/shgaurav1705/AI-ATS-Resume-System.git
cd ats-resume-scorer
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the environment

Windows:

```bash
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the application

```bash
uvicorn backend.main:app --reload
```

## 📌 Project Status

Currently under development. Features and implementation will be added incrementally.

## 👨‍💻 Author

Gaurav Hajare