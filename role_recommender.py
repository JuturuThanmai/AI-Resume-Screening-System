def recommend_roles(skills):

    skills = [skill.lower() for skill in skills]

    roles = []

    if "python" in skills and "sql" in skills:
        roles.append("Data Analyst")

    if "python" in skills and "machine learning" in skills:
        roles.append("Machine Learning Engineer")

    if (
        "python" in skills and
        "sql" in skills and
        "power bi" in skills
    ):
        roles.append("Business Analyst")

    if "java" in skills and "sql" in skills:
        roles.append("Backend Developer")

    if (
        "html" in skills and
        "css" in skills and
        "javascript" in skills
    ):
        roles.append("Frontend Developer")

    if "python" in skills:
        roles.append("Python Developer")

    if not roles:
        roles.append("General Software Developer")

    return list(set(roles))