def calculate_job_match(resume_skills, job_skills):

    resume_skills = [skill.lower() for skill in resume_skills]
    job_skills = [skill.lower() for skill in job_skills]

    matched = []

    missing = []

    for skill in job_skills:

        if skill in resume_skills:
            matched.append(skill)
        else:
            missing.append(skill)

    if len(job_skills) == 0:
        score = 0
    else:
        score = round(
            (len(matched) / len(job_skills)) * 100
        )

    return score, matched, missing