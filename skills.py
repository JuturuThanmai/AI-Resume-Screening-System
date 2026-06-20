def extract_skills(resume_text):

    skills_database = [

        "Python",
        "Java",
        "C",
        "C++",
        "SQL",
        "MySQL",
        "MongoDB",

        "Machine Learning",
        "Artificial Intelligence",

        "Pandas",
        "NumPy",

        "Power BI",

        "HTML",
        "CSS",
        "JavaScript",
        "React",
        "Node.js",

        "Git",
        "GitHub",

        "AWS",

        "DSA"
    ]

    found_skills = []

    resume_text = resume_text.lower()

    for skill in skills_database:

        if skill.lower() in resume_text:
            found_skills.append(skill)

    return found_skills