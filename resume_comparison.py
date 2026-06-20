def compare_resumes(resume_scores):

    ranked_resumes = sorted(
        resume_scores,
        key=lambda x: x["score"],
        reverse=True
    )

    return ranked_resumes