
from modules.preprocessing import preprocess_text
from modules.similarity import calculate_similarity
from modules.skill_extractor import compare_skills
from modules.candidate_analysis import analyze_candidate


def check_education_status(candidate, required):
    """Compare candidate and required education."""

    if candidate == "Not Mentioned" or required == "Not Mentioned":
        return "Not Mentioned"

    bachelor_degrees = ["B.TECH", "B.E.", "BACHELOR"]
    master_degrees = ["M.TECH", "MASTER", "MBA"]

    if candidate == required:
        return "Matched"

    if candidate in bachelor_degrees and required in bachelor_degrees:
        return "Matched"

    if candidate in master_degrees and required in master_degrees:
        return "Matched"

    return "Not Matched"


def check_experience_status(candidate, required):
    """Compare candidate experience with required experience."""

    if candidate == "Not Mentioned" or required == "Not Mentioned":
        return "Not Mentioned"

    candidate_years = 0 if candidate == "Fresher" else None

    if candidate_years is None:
        try:
            candidate_years = float(candidate.split()[0])
        except (ValueError, IndexError):
            return "Not Mentioned"

    try:
        if "-" in required:
            minimum, maximum = required.split("-")
            minimum = float(minimum)
            maximum = float(maximum.split()[0])
        else:
            minimum = float(required.split()[0])
            maximum = minimum

        if minimum <= candidate_years <= maximum:
            return "Matched"

        return "Not Matched"

    except (ValueError, IndexError):
        return "Not Mentioned"


def match_resume(resume_text, job_description):
    """Perform complete resume and job description matching."""

    if not resume_text.strip() or not job_description.strip():
        raise ValueError("Resume and Job Description cannot be empty.")

    # Step 1: NLP preprocessing
    clean_resume = preprocess_text(resume_text)
    clean_job = preprocess_text(job_description)

    # Step 2: Text similarity
    similarity_score = calculate_similarity(
        clean_resume,
        clean_job
    )

    # Step 3: Skills matching
    skill_result = compare_skills(
        resume_text,
        job_description
    )

    # Step 4: Education and experience analysis
    candidate_result = analyze_candidate(
        resume_text,
        job_description
    )

    education_status = check_education_status(
        candidate_result["resume_education"],
        candidate_result["required_education"]
    )

    experience_status = check_experience_status(
        candidate_result["resume_experience"],
        candidate_result["required_experience"]
    )

    # Step 5: Overall score
    overall_score = (
        skill_result["match_percentage"] * 0.60
        + similarity_score * 0.25
        + (10 if education_status == "Matched" else 0)
        + (5 if experience_status == "Matched" else 0)
    )

    return {
        "similarity_score": similarity_score,
        "skills": skill_result,
        "candidate": candidate_result,
        "education_status": education_status,
        "experience_status": experience_status,
        "overall_score": round(overall_score, 2)
    }
