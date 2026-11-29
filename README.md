
# AI-Based Multiple Resume Screening and Job Matching System

## Project Overview
ResumeAI is a web-based application developed using Python and Streamlit. It helps screen multiple candidate resumes against a single job description and ranks candidates based on their matching scores.

## Key Features
- Multiple PDF Resume Upload
- Automatic Resume Text Extraction
- Skills Matching and Missing Skills Detection
- Education Matching
- Experience Matching
- Text Similarity Analysis
- Overall Candidate Matching Score
- Candidate Ranking and Shortlisting
- PDF and CSV Report Generation

## Technologies Used
- Python
- Streamlit
- Pandas
- PyPDF
- Scikit-learn
- NLTK
- ReportLab

## Project Structure
```text
MINI_PROJECT/
├── app.py
├── config.py
├── requirements.txt
├── test_pdf.py
└── modules/
    ├── batch_processor.py
    ├── candidate_analysis.py
    ├── matching.py
    ├── preprocessing.py
    ├── resume_parser.py
    ├── similarity.py
    └── skill_extractor.py
```

## Installation and Setup

1. Clone the repository:
   ```bash
   git clone https://github.com/anupam6060/AI-Resume-Screening-and-Job-Matching.git
   ```

2. Open the project folder:
   ```bash
   cd AI-Resume-Screening-and-Job-Matching
   ```

3. Create a virtual environment:
   ```bash
   python -m venv venv
   ```

4. Activate the virtual environment on Windows:
   ```bash
   .\venv\Scripts\Activate.ps1
   ```

5. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

6. Run the application:
   ```bash
   streamlit run app.py
   ```

## Purpose
This project aims to simplify the initial resume screening process by comparing candidate qualifications with job requirements and helping recruiters identify suitable candidates.

## Author
Developed as a B.Tech Minor Project.
