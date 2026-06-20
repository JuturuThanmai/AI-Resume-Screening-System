def classify_resume(skills):

    skills = [
        skill.lower()
        for skill in skills
    ]

    if (
        "machine learning" in skills
        or
        "deep learning" in skills
    ):
        return "AI / Machine Learning"

    elif (
        "power bi" in skills
        or
        "sql" in skills
    ):
        return "Data Analytics"

    elif (
        "html" in skills
        and
        "css" in skills
        and
        "javascript" in skills
    ):
        return "Web Development"

    elif "java" in skills:
        return "Backend Development"

    return "Software Development"