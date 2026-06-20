import streamlit as st
import pdfplumber
import plotly.express as px
import plotly.graph_objects as go
from io import StringIO

from skills import extract_skills
from ats import calculate_ats_score
from role_recommender import recommend_roles
from job_matcher import calculate_job_match
from suggestions import get_resume_suggestions
from resume_ranker import rank_resume
from pdf_report import generate_pdf_report
from resume_comparison import compare_resumes
from resume_classifier import classify_resume


st.set_page_config(
    page_title="AI Resume Screening System",
    page_icon="📄",
    layout="wide"
)

# -------------------------
# CUSTOM UI
# -------------------------

st.markdown("""
<style>

.stApp{
    background: linear-gradient(
        135deg,
        #0f172a,
        #111827,
        #1e293b
    );
}

.main-title{
    text-align:center;
    font-size:48px;
    font-weight:bold;
    color:#38bdf8;
}

.sub-title{
    text-align:center;
    color:#cbd5e1;
    font-size:18px;
    margin-bottom:25px;
}

[data-testid="metric-container"]{
    background:rgba(255,255,255,0.08);
    border-radius:18px;
    padding:15px;
    border:1px solid rgba(255,255,255,0.15);
}

.stButton > button{
    width:100%;
    background:linear-gradient(
        90deg,
        #06b6d4,
        #3b82f6
    );
    color:white;
    font-weight:bold;
    border-radius:12px;
    height:3em;
}

</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="main-title">
🤖 AI Resume Intelligence Platform
</div>

<div class="sub-title">
Analyze • Rank • Match • Optimize
</div>
""", unsafe_allow_html=True)

st.info("""
📄 Upload Resume

🎯 Match With Job Description

📊 ATS Score Analysis

🏆 Resume Ranking

💼 Career Recommendations
""")

uploaded_files = st.file_uploader(
    "Upload Resume PDF Files",
    type=["pdf"],
    accept_multiple_files=True
)

job_description = st.text_area(
    "📋 Paste Job Description",
    height=180
)

analyze = st.button(
    "🚀 Analyze Resume"
)


def extract_resume_text(uploaded_file):

    text_data = ""

    with pdfplumber.open(uploaded_file) as pdf:

        for page in pdf.pages:

            text = page.extract_text()

            if text:
                text_data += text + "\n"

    return text_data


if uploaded_files and analyze:

    uploaded_file = uploaded_files[0]

    resume_text = extract_resume_text(
        uploaded_file
    )

    skills = extract_skills(
        resume_text
    )

    required_skills = [
        "Python",
        "SQL",
        "Git"
    ]

    jd_skills = []

    if job_description:

        jd_skills = extract_skills(
            job_description
        )

        if len(jd_skills) > 0:
            required_skills = jd_skills

    score, matched_skills, missing_skills = calculate_ats_score(
        skills,
        required_skills
    )

    suggestions = get_resume_suggestions(
        missing_skills,
        score
    )

    recommended_roles = recommend_roles(
        skills
    )

    category = classify_resume(
        skills
    )

    match_score = 0
    matched_jd = []
    missing_jd = []

    if job_description:

        match_score, matched_jd, missing_jd = calculate_job_match(
            skills,
            jd_skills
        )

    final_score, rank = rank_resume(
        score,
        match_score
    )

    if final_score >= 85:
        st.balloons()

    tab1, tab2, tab3, tab4 = st.tabs(
        [
            "📊 Dashboard",
            "🛠 Skills Analysis",
            "🎯 JD Match",
            "📄 Reports"
        ]
    )
        # ==================================
    # DASHBOARD TAB
    # ==================================

    with tab1:

        st.subheader("📈 Resume Dashboard")

        col1, col2, col3, col4 = st.columns(4)

        col1.metric(
            "ATS Score",
            f"{score}%"
        )

        col2.metric(
            "Skills Found",
            len(skills)
        )

        col3.metric(
            "Missing Skills",
            len(missing_skills)
        )

        col4.metric(
            "JD Match",
            f"{match_score}%"
        )

        gauge = go.Figure(
            go.Indicator(
                mode="gauge+number",
                value=score,
                title={"text": "ATS Score"},
                gauge={
                    "axis": {"range": [0, 100]},
                    "steps": [
                        {
                            "range": [0, 50],
                            "color": "lightcoral"
                        },
                        {
                            "range": [50, 80],
                            "color": "khaki"
                        },
                        {
                            "range": [80, 100],
                            "color": "lightgreen"
                        }
                    ]
                }
            )
        )

        st.plotly_chart(
            gauge,
            use_container_width=True
        )

        if score >= 80:

            st.success(
                "🟢 ATS Ready Resume"
            )

        elif score >= 60:

            st.warning(
                "🟡 Good Resume - Needs Improvement"
            )

        else:

            st.error(
                "🔴 Low ATS Score"
            )

        st.markdown(
            f"""
            ### 🏷 Resume Category
            **{category}**
            """
        )

        st.markdown(
            f"""
            ### 🏆 Candidate Rank
            **{rank}**
            """
        )

        st.progress(
            int(final_score)
        )

        st.markdown(
            f"## 💪 Resume Strength: {final_score}%"
        )

        st.subheader(
            "💼 Recommended Roles"
        )

        for role in recommended_roles:

            st.success(role)

    # ==================================
    # SKILLS ANALYSIS TAB
    # ==================================

    with tab2:

        st.subheader(
            "🛠 Detected Skills"
        )

        if skills:

            for skill in skills:

                st.success(skill)

        else:

            st.warning(
                "No skills detected."
            )

        st.subheader(
            "✅ Matched Skills"
        )

        if matched_skills:

            for skill in matched_skills:

                st.success(skill)

        st.subheader(
            "❌ Missing Skills"
        )

        if missing_skills:

            for skill in missing_skills:

                st.error(skill)

        else:

            st.success(
                "Excellent Match"
            )

        st.subheader(
            "💡 Suggestions"
        )

        for suggestion in suggestions:

            st.info(
                suggestion
            )

        pie_chart = px.pie(
            names=[
                "Matched Skills",
                "Missing Skills"
            ],
            values=[
                len(matched_skills),
                len(missing_skills)
            ],
            hole=0.4
        )

        st.plotly_chart(
            pie_chart,
            use_container_width=True
        )
            # ==================================
    # JD MATCH TAB
    # ==================================

    with tab3:

        if job_description:

            st.metric(
                "Job Match Score",
                f"{match_score}%"
            )

            st.subheader(
                "✅ Matched JD Skills"
            )

            if matched_jd:

                for skill in matched_jd:

                    st.success(skill)

            st.subheader(
                "❌ Missing JD Skills"
            )

            if missing_jd:

                for skill in missing_jd:

                    st.error(skill)

            else:

                st.success(
                    "Perfect Match"
                )

        else:

            st.warning(
                "Paste a Job Description first."
            )

    # ==================================
    # REPORTS TAB
    # ==================================

    with tab4:

        st.subheader(
            "📄 Download Reports"
        )

        pdf_file = generate_pdf_report(
            score,
            match_score,
            final_score,
            rank,
            skills,
            matched_skills,
            missing_skills,
            recommended_roles,
            suggestions
        )

        with open(
            pdf_file,
            "rb"
        ) as pdf:

            st.download_button(
                label="📄 Download PDF Report",
                data=pdf,
                file_name="ATS_Report.pdf",
                mime="application/pdf"
            )

        report = StringIO()

        report.write(
            "AI RESUME SCREENING REPORT\n\n"
        )

        report.write(
            f"ATS Score: {score}%\n"
        )

        report.write(
            f"JD Match Score: {match_score}%\n"
        )

        report.write(
            f"Overall Score: {final_score}%\n"
        )

        report.write(
            f"Rank: {rank}\n"
        )

        st.download_button(
            label="📥 Download TXT Report",
            data=report.getvalue(),
            file_name="ATS_Report.txt",
            mime="text/plain"
        )

    # ==================================
    # RESUME LEADERBOARD
    # ==================================

    st.markdown("---")

    st.markdown(
        "## 🏆 Resume Leaderboard"
    )

    resume_scores = []

    for file in uploaded_files:

        text = extract_resume_text(
            file
        )

        temp_skills = extract_skills(
            text
        )

        temp_score, _, _ = calculate_ats_score(
            temp_skills,
            required_skills
        )

        resume_scores.append(
            {
                "name": file.name,
                "score": temp_score
            }
        )

    ranked_resumes = compare_resumes(
        resume_scores
    )

    for idx, resume in enumerate(
        ranked_resumes,
        start=1
    ):

        st.success(
            f"#{idx} - {resume['name']} | ATS Score: {resume['score']}%"
        )

else:

    st.info(
        "👆 Upload a resume and click Analyze Resume to start."
    )