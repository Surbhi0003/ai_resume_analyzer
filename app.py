import streamlit as st
import pandas as pd
import plotly.express as px
from fpdf import FPDF

from resume_parser import extract_text
from text_cleaner import clean_text
from skill_extractor import load_skill_dictionary, extract_skills
from job_matcher import load_job_roles, evaluate_roles
from roadmap_generator import generate_roadmap

def create_pdf_report(target_role, score, matched_skills, missing_skills, top_3, roadmap_steps):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_auto_page_break(auto=True, margin=15)

    # Title
    pdf.set_font("Helvetica", "B", 16)
    pdf.cell(0, 10, "AI Resume Analysis & Job Recommendation Report", ln=True, align="C")
    pdf.ln(5)

    # Target Role & Score
    pdf.set_font("Helvetica", "B", 12)
    pdf.cell(0, 8, f"Target Role: {target_role}", ln=True)
    pdf.cell(0, 8, f"Resume Match Score: {score}%", ln=True)
    pdf.ln(4)

    # Skills Found
    pdf.set_font("Helvetica", "B", 12)
    pdf.cell(0, 8, "Skills Found in Resume:", ln=True)
    pdf.set_font("Helvetica", "", 11)
    found_str = ", ".join(matched_skills) if matched_skills else "None detected"
    pdf.multi_cell(0, 6, found_str)
    pdf.ln(4)

    # Missing Skills
    pdf.set_font("Helvetica", "B", 12)
    pdf.cell(0, 8, "Missing Skills (Skill Gaps):", ln=True)
    pdf.set_font("Helvetica", "", 11)
    missing_str = ", ".join(missing_skills) if missing_skills else "No missing skills!"
    pdf.multi_cell(0, 6, missing_str)
    pdf.ln(4)

    # Top 3 Recommended Roles
    pdf.set_font("Helvetica", "B", 12)
    pdf.cell(0, 8, "Top Recommended Job Roles:", ln=True)
    pdf.set_font("Helvetica", "", 11)
    for idx, r in enumerate(top_3, start=1):
        pdf.cell(0, 6, f"{idx}. {r['role']} - {r['score']}%", ln=True)
    pdf.ln(4)

    # Learning Roadmap
    pdf.set_font("Helvetica", "B", 12)
    pdf.cell(0, 8, "Suggested Learning Roadmap:", ln=True)
    pdf.set_font("Helvetica", "", 11)
    for step in roadmap_steps:
        clean_step = step.replace("**", "").replace("—", "-")
        pdf.multi_cell(0, 6, f"- {clean_step}")
    pdf.ln(6)

    # Responsible AI Disclaimer
    pdf.set_font("Helvetica", "I", 9)
    pdf.multi_cell(
        0,
        5,
        "Disclaimer: Match scores are educational estimates based on skills and keywords, not automated recruiter decisions. Missing keywords do not necessarily indicate a lack of ability."
    )

    return bytes(pdf.output())

st.set_page_config(page_title="AI Resume Analyzer", layout="wide")

st.title("AI Resume Analyzer & Job Recommendation System")
st.info("Note: Match scores are educational estimates based on skills and keywords—not recruiter decisions. Missing keywords do not necessarily mean a lack of ability. Uploaded resumes are processed in memory and not stored.")

skill_df = load_skill_dictionary()
roles_df = load_job_roles()

uploaded_file = st.file_uploader("Upload your Resume (PDF or DOCX)", type=["pdf", "docx"])

if uploaded_file:
    if uploaded_file.size > 5 * 1024 * 1024:
        st.error("File size exceeds 5MB limit.")
        st.stop()

    st.success(f"Uploaded: **{uploaded_file.name}**")

    raw_text = extract_text(uploaded_file)
    cleaned_text = clean_text(raw_text)
    found_skills, categorized_skills = extract_skills(cleaned_text, skill_df)
    role_results = evaluate_roles(cleaned_text, found_skills, roles_df)

    # Display All Extracted Skills Grouped by Category
    st.subheader("All Extracted Skills (Grouped by Category)")
    if categorized_skills:
        for category, skills in categorized_skills.items():
            st.markdown(f"**{category}:** {', '.join(skills)}")
    else:
        st.write("No technical skills detected from the dictionary.")

    # Top Recommended Roles
    st.subheader("Top 3 Recommended Job Roles")
    top_3 = role_results[:3]
    cols = st.columns(3)
    for col, res in zip(cols, top_3):
        col.metric(label=res["role"], value=f"{res['score']}%")

    # Match Score Chart
    chart_df = pd.DataFrame([{"Job Role": r["role"], "Match Score (%)": r["score"]} for r in role_results])
    fig = px.bar(chart_df, x="Match Score (%)", y="Job Role", orientation="h", range_x=[0, 100])
    fig.update_layout(yaxis={"categoryorder": "total ascending"})
    st.plotly_chart(fig, use_container_width=True)

    # Target Role Deep-Dive
    st.subheader("Target Role Skill-Gap Analysis & Learning Roadmap")
    selected_role_name = st.selectbox("Select Target Role", [r["role"] for r in role_results])
    selected_res = next(r for r in role_results if r["role"] == selected_role_name)

    st.metric(f"{selected_role_name} Match Score", f"{selected_res['score']}%")

    c1, c2 = st.columns(2)
    with c1:
        st.markdown("**Skills Found in Resume:**")
        st.write(", ".join(selected_res["matched_skills"]) if selected_res["matched_skills"] else "None detected")
    with c2:
        st.markdown("**Missing Skills (Skill Gaps):**")
        st.write(", ".join(selected_res["missing_skills"]) if selected_res["missing_skills"] else "No missing skills!")

    st.markdown("### Suggested Learning Roadmap")
    roadmap_steps = generate_roadmap(selected_res["missing_skills"], skill_df)
    for step in roadmap_steps:
        st.markdown(f"- {step}")

    # Downloadable PDF Analysis Report
    pdf_bytes = create_pdf_report(
        target_role=selected_role_name,
        score=selected_res["score"],
        matched_skills=selected_res["matched_skills"],
        missing_skills=selected_res["missing_skills"],
        top_3=top_3,
        roadmap_steps=roadmap_steps
    )
    st.download_button(
        label="Download Analysis Report (PDF)",
        data=pdf_bytes,
        file_name="resume_analysis_report.pdf",
        mime="application/pdf"
    )