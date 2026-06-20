def calculate_job_match(resume_skills, job_skills):

    matched_skills = list(
        set(resume_skills) & set(job_skills)
    )

    missing_skills = list(
        set(job_skills) - set(resume_skills)
    )

    if len(job_skills) == 0:
        score = 0
    else:
        score = (
            len(matched_skills)
            / len(job_skills)
        ) * 100

    return round(score, 2), matched_skills, missing_skills