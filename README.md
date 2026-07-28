# ResumeIQ – Resume Analysis Platform

A web-based resume analysis application built with **Flask** that helps users evaluate their resumes against a job description. The application extracts text from PDF resumes, compares them with the provided job description using NLP techniques, calculates an ATS compatibility score, identifies missing skills, and provides actionable improvement suggestions.

---

## Features

* 📄 Upload resume in PDF format
* 🎯 Compare resume with a target job description
* 📊 ATS compatibility score
* 🔍 Skill gap analysis
* 🧠 NLP-based semantic similarity matching
* 📋 Resume section detection
* 💡 Personalized improvement suggestions
* 📈 Interactive dashboard with charts
* ⚠️ File validation and error handling

---

## Tech Stack

### Backend

* Python
* Flask

### NLP & Machine Learning

* Sentence Transformers
* Scikit-learn
* NumPy

### PDF Processing

* PyPDF

### Frontend

* HTML5
* CSS3
* Jinja2 Templates
* Chart.js

---

## Project Structure

```text
AI_Resume_Analyzer/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── uploads/
├── models/
│
├── utils/
│   ├── __init__.py
│   ├── pdf_extractor.py
│   ├── analyzer.py
│   └── skill_matcher.py
│
├── templates/
│   └── index.html
│
├── static/
│   └── style.css
│
└── venv/
```

---

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/yourusername/AI-Resume-Analyzer.git
```

### 2. Navigate to the project

```bash
cd AI-Resume-Analyzer
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

**Windows**

```bash
venv\Scripts\activate
```

**macOS/Linux**

```bash
source venv/bin/activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
python app.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000
```

---

## How It Works

1. Upload a PDF resume.
2. Paste the target job description.
3. The application extracts text from the resume.
4. NLP techniques compare the resume with the job description.
5. An ATS compatibility score is generated.
6. Skills are categorized as matched or missing.
7. Resume sections are detected.
8. Improvement suggestions are displayed through an interactive dashboard.

---

## Sample Workflow

```text
Upload Resume
        │
        ▼
Extract PDF Text
        │
        ▼
Analyze Resume
        │
        ▼
Calculate ATS Score
        │
        ▼
Detect Skills & Missing Keywords
        │
        ▼
Generate Suggestions
        │
        ▼
Display Dashboard
```

---

## Future Improvements

* Support DOCX resumes
* Multiple resume comparisons
* Resume history
* Export analysis reports
* Dark and light theme switch
* Custom job role templates

---

## Learning Outcomes

This project helped me gain practical experience with:

* Flask web development
* REST-style request handling
* PDF text extraction
* Natural Language Processing (NLP)
* Semantic similarity
* Data visualization with Chart.js
* Frontend and backend integration
* Error handling and input validation

---

## Author

**Shubhangi Jha**

B.Tech Computer Science Engineering (Big Data Analytics)

Interested in Data Analytics, Business Analytics, Python, SQL, and Data Visualization.

---

## License

This project is intended for educational and portfolio purposes.
