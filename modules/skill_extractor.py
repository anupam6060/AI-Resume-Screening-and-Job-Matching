import re

SKILL_DATABASE = [
    "python",
    "java",
    "c++",
    "sql",
    "html",
    "css",
    "javascript",
    "django",
    "spring boot",
    "flask",
    "react",
    "machine learning",
    "deep learning",
    "data analysis",
    "pandas",
    "numpy",
    "scikit-learn",
    "nlp",
    "streamlit",
    "excel",
    "power bi",
    "tableau",
    "git",
    "aws",
    "docker",
]


def extract_skills(text):
    """Extract explicitly mentioned skills from text."""

    if not isinstance(text, str):
        return []

    text = text.lower()

    found_skills = []

    for skill in SKILL_DATABASE:
        pattern = r"(?<![a-z0-9])" + re.escape(skill) + r"(?![a-z0-9])"

        if re.search(pattern, text):
            found_skills.append(skill)

    return sorted(set(found_skills))


def compare_skills(resume_text, job_description):
    """Compare resume skills with required job skills."""

    resume_skills = extract_skills(resume_text)
    required_skills = extract_skills(job_description)

    matched_skills = [
        skill for skill in required_skills
        if skill in resume_skills
    ]

    missing_skills = [
        skill for skill in required_skills
        if skill not in resume_skills
    ]

    if required_skills:
        match_percentage = round(
            len(matched_skills) / len(required_skills) * 100,
            2
        )
    else:
        match_percentage = 0.0

    return {
        "resume_skills": resume_skills,
        "required_skills": required_skills,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "match_percentage": match_percentage,
    }
