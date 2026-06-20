def get_resume_suggestions(missing_skills, score):

    suggestions = []

    if score < 70:
        suggestions.append("Improve resume by adding more relevant skills.")

    if "Power BI" in missing_skills:
        suggestions.append("Consider learning and adding Power BI.")

    if "Git" in missing_skills:
        suggestions.append("Add Git/GitHub experience.")

    if "Machine Learning" in missing_skills:
        suggestions.append("Include ML projects if applicable.")

    if not suggestions:
        suggestions.append("Excellent resume profile!")

    return suggestions