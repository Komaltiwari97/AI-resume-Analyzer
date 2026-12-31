# AI-Based Resume Analyzer & Job Matching Platform

An intelligent resume analysis platform designed to help job seekers understand their skills, evaluate their resumes, and improve their alignment with job requirements.

## About the Project

The AI-Based Resume Analyzer is a Python-based application that extracts information from PDF resumes and identifies technical skills.

The goal is to develop a platform that can compare resumes with job descriptions, calculate matching scores, identify missing skills, and provide useful career insights.

## Current Features

- Upload resumes in PDF format.
- Extract readable text from PDF resumes.
- Automatically identify technical skills using a skill dictionary.
- Display extracted resume content through a Streamlit interface.

## Upcoming Features

- Job description analysis.
- Resume and job description matching score.
- Missing skill identification.
- Resume improvement suggestions.
- MySQL database integration.
- Analysis history and dashboard.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming |
| Streamlit | Web application interface |
| PyMuPDF | PDF text extraction |
| Pandas | Data processing |
| Scikit-learn | Text similarity and matching |
| MySQL | Database management |
| Git & GitHub | Version control |

## Project Structure

```text
AI-Resume-Analyzer/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── database/
│   └── db_connection.py
│
├── modules/
│   ├── resume_parser.py
│   └── skill_extractor.py
│
├── data/
│   └── skills_dictionary.json
│
└── pages/
```

*Some modules and folders will be added as development progresses.*

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Komaltiwari97/AI-Resume-Analyzer.git
cd AI-Resume-Analyzer
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the environment (Windows)

```bash
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the application

```bash
streamlit run app.py
```

## Project Status

Currently under development. New features and improvements will be added progressively.

## Author

**Komal Tiwari**

- GitHub: [Komaltiwari97](https://github.com/Komaltiwari97)
- LinkedIn: [Komal Tiwari](https://www.linkedin.com/in/komal-tiwari-061a79344/)

---

---
If you find this project interesting, feel free to explore the repository and follow its development.
## Resume Skill Extraction Module

Added a skill extraction module that identifies technical skills from resume text using Python and Regular Expressions (Regex).

### Features
- Automatic skill detection from resume text.
- Categorizes skills into different domains.
- Supports Regex-based matching to reduce false matches.
- Identifies skills in the following categories:
  - Programming
  - Data Analysis
  - Machine Learning
  - Database

### Technologies Used
- Python 3.14.6
- Regular Expressions (re module)

### How to Run

```bash
python modules/test_skills_extractor.py
```

### Current Development Status
- [x] PDF resume text extraction
- [x] Basic skill extraction
- [x] Regex-based skill matching
- [ ] Job description analysis
- [ ] Resume-job matching score
- [ ] Missing skills identification
- [ ] Streamlit dashboard integration
- [ ] MySQL integration
