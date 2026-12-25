# ATS Resume Scorer

A Python-based ATS (Applicant Tracking System) Resume Scorer designed to help job seekers evaluate their resumes against job requirements. The project is being developed with a FastAPI backend, Supabase database integration, and modular utilities for file validation and analysis.

## 🚀 Project Overview

ATS Resume Scorer aims to help candidates understand how well their resumes align with job descriptions by identifying relevant keywords, matching skills, and highlighting potential areas for improvement.

The backend is currently under development, with API structure, configuration management, database integration, and utility modules being built incrementally.

## ✨ Planned Features

- Resume upload and file validation
- Resume text extraction
- ATS compatibility scoring
- Job description and resume matching
- Keyword match analysis
- Skill gap identification
- Resume improvement suggestions
- Detailed analysis reports
- User analysis history

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Backend development |
| FastAPI | REST API development |
| Pydantic | Data validation and schemas |
| Supabase | Database and analysis storage |
| HTTPX | Asynchronous HTTP requests |
| python-magic | File type detection |
| pdfplumber | PDF text extraction (planned/in progress) |
| PyPDF2 | PDF processing (planned/in progress) |
| python-docx | DOCX processing (planned/in progress) |
| Uvicorn | ASGI server |

## 📁 Project Structure

```text
backend/
├── api/
│   └── routes.py
├── core/
│   └── config.py
├── database/
│   └── supabase_db.py
├── models/
│   └── schemas.py
├── services/
├── utils/
│   └── file_utils.py
├── main.py
└── .env

.gitignore
README.md
requirements.txt
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/shgaurav1705/AI-ATS-Resume-System.git
cd AI-ATS-Resume-System
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

**Windows:**

```bash
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file in the project root and add the required configuration values.

Example:

```env
SUPABASE_URL=your_supabase_project_url
SUPABASE_KEY=your_supabase_api_key
```

Add other environment variables required by your configuration module.

**Important:** Never commit your `.env` file or expose API keys and credentials publicly.

### 6. Run the application

```bash
uvicorn backend.main:app --reload
```

The API will be available locally at:

```text
http://127.0.0.1:8000
```

FastAPI interactive API documentation:

```text
http://127.0.0.1:8000/docs
```

## 📌 Project Status

🚧 **Currently under development**

The project is being developed incrementally. Backend configuration, API structure, database integration, and supporting utilities are being implemented. Resume parsing and AI-powered analysis features will be developed in subsequent stages.

## 👨‍💻 Author

**Gaurav Hajare**

