
import re


EDUCATION_LEVELS = [
    "phd",
    "b.tech",
    "bachelor",
    "b.e.",
    "m.tech",
    "master",
    "mba",
    "diploma",
    "12th",
    "10th",
]


def extract_education(text):
    """Identify education explicitly mentioned in text."""

    text = text.lower()

    for education in EDUCATION_LEVELS:
        if education in text:
            return education.upper()

    return "Not Mentioned"


def extract_experience(text):
    """Identify explicitly mentioned years of experience."""

    text = text.lower()

    if re.search(r"\bfresher\b|\bfresh graduate\b", text):
        return "Fresher"

    range_pattern = r"\b(\d+(?:\.\d+)?)\s*[-–—to]+\s*(\d+(?:\.\d+)?)\s*years?\b"

    range_match = re.search(range_pattern, text)

    if range_match:
        return (
            range_match.group(1)
            + "-"
            + range_match.group(2)
            + " Years"
        )
    patterns = [
        r"(\d+(?:\.\d+)?)\+?\s*years?\s+of\s+experience",
        r"experience\s+of\s+(\d+(?:\.\d+)?)\+?\s*years?",
        r"(\d+(?:\.\d+)?)\+?\s*years?\s+experience",
    ]

    for pattern in patterns:
        match = re.search(pattern, text)

        if match:
            return match.group(1) + " Years"

    return "Not Mentioned"


def analyze_candidate(resume_text, job_description):
    """Analyze candidate education and experience information."""

    resume_education = extract_education(resume_text)
    required_education = extract_education(job_description)

    resume_experience = extract_experience(resume_text)
    required_experience = extract_experience(job_description)

    return {
        "resume_education": resume_education,
        "required_education": required_education,
        "resume_experience": resume_experience,
        "required_experience": required_experience,
    }
