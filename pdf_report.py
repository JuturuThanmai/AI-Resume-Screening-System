from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)

from reportlab.lib.styles import getSampleStyleSheet


def generate_pdf_report(
    score,
    match_score,
    final_score,
    rank,
    skills,
    matched_skills,
    missing_skills,
    recommended_roles,
    suggestions
):

    pdf_file = "ATS_Report.pdf"

    doc = SimpleDocTemplate(pdf_file)

    styles = getSampleStyleSheet()

    content = []

    content.append(
        Paragraph(
            "AI Resume Screening Report",
            styles["Title"]
        )
    )

    content.append(Spacer(1, 12))

    content.append(
        Paragraph(
            f"<b>ATS Score:</b> {score}%",
            styles["Normal"]
        )
    )

    content.append(
        Paragraph(
            f"<b>Job Match Score:</b> {match_score}%",
            styles["Normal"]
        )
    )

    content.append(
        Paragraph(
            f"<b>Overall Score:</b> {final_score}%",
            styles["Normal"]
        )
    )

    content.append(
        Paragraph(
            f"<b>Rank:</b> {rank}",
            styles["Normal"]
        )
    )

    content.append(Spacer(1, 12))

    content.append(
        Paragraph(
            "<b>Detected Skills</b>",
            styles["Heading2"]
        )
    )

    for skill in skills:
        content.append(
            Paragraph(
                f"• {skill}",
                styles["Normal"]
            )
        )

    content.append(Spacer(1, 12))

    content.append(
        Paragraph(
            "<b>Missing Skills</b>",
            styles["Heading2"]
        )
    )

    for skill in missing_skills:
        content.append(
            Paragraph(
                f"• {skill}",
                styles["Normal"]
            )
        )

    content.append(Spacer(1, 12))

    content.append(
        Paragraph(
            "<b>Recommended Roles</b>",
            styles["Heading2"]
        )
    )

    for role in recommended_roles:
        content.append(
            Paragraph(
                f"• {role}",
                styles["Normal"]
            )
        )

    content.append(Spacer(1, 12))

    content.append(
        Paragraph(
            "<b>Suggestions</b>",
            styles["Heading2"]
        )
    )

    for suggestion in suggestions:
        content.append(
            Paragraph(
                f"• {suggestion}",
                styles["Normal"]
            )
        )

    doc.build(content)

    return pdf_file