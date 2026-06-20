def calculate_ats_score(found_skills, required_skills):

    matched_skills = list(
        set(found_skills) & set(required_skills)
    )

    missing_skills = list(
        set(required_skills) - set(found_skills)
    )

    if len(required_skills) == 0:
        score = 0
    else:
        score = (
            len(matched_skills)
            / len(required_skills)
        ) * 100

    return round(score, 2), matched_skills, missing_skills