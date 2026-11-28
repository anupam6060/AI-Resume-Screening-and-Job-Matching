
from modules.resume_parser import extract_resume_text
from modules.matching import match_resume


def process_multiple_resumes(uploaded_files, job_description):
    """
    Process multiple PDF resumes against one job description.
    """

    if not uploaded_files:
        raise ValueError("Please upload at least one resume.")

    if not job_description.strip():
        raise ValueError("Job Description cannot be empty.")

    results = []

    for uploaded_file in uploaded_files:

        filename = uploaded_file.name

        try:
            # Step 1: Extract resume text
            extraction = extract_resume_text(uploaded_file)

            if not extraction["success"]:
                results.append({
                    "filename": filename,
                    "status": "Failed",
                    "error": extraction["error"],
                    "overall_score": 0.0
                })
                continue

            # Step 2: Match resume with job description
            analysis = match_resume(
                extraction["text"],
                job_description
            )

            # Step 3: Store candidate result
            results.append({
                "filename": filename,
                "status": "Processed",
                "error": None,
                "resume_text": extraction["text"],
                "overall_score": analysis["overall_score"],
                "similarity_score": analysis["similarity_score"],
                "skills": analysis["skills"],
                "candidate": analysis["candidate"],
                "education_status": analysis["education_status"],
                "experience_status": analysis["experience_status"]
            })

        except Exception as error:
            results.append({
                "filename": filename,
                "status": "Failed",
                "error": str(error),
                "overall_score": 0.0
            })

    # Step 4: Rank successfully processed candidates
    results.sort(
        key=lambda result: (
            result["status"] == "Processed",
            result["overall_score"]
        ),
        reverse=True
    )

    return results
