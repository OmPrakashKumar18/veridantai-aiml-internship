import sys
from pathlib import Path

import streamlit as st


# Project paths
BASE_DIR = Path(__file__).resolve().parents[2]
DAY10_DIR = BASE_DIR / "day10_match_report"

sys.path.insert(0, str(DAY10_DIR))

from app.combined_matcher import generate_ranked_reports


# Page configuration
st.set_page_config(
    page_title="Explainable Resume Match Report",
    page_icon="📊",
    layout="wide"
)


# Application title
st.title("📊 Explainable Resume Match Report")

st.write(
    "Explore ranked resume-job matches using combined "
    "hybrid similarity and skill coverage scores."
)

st.info(
    "This is a synthetic-data demonstration tool designed "
    "to support human review, not automated hiring decisions."
)


# Available jobs
jobs = {
    "J001": "Python Developer",
    "J002": "Data Scientist",
    "J003": "Machine Learning Engineer",
    "J004": "Backend Developer",
    "J005": "NLP Engineer"
}


# Sidebar controls
st.sidebar.header("Match Configuration")

selected_job = st.sidebar.selectbox(
    "Select Job",
    options=list(jobs.keys()),
    format_func=lambda job_id: (
        f"{job_id} - {jobs[job_id]}"
    )
)

top_k = st.sidebar.slider(
    "Number of Results",
    min_value=1,
    max_value=10,
    value=5
)

generate_button = st.sidebar.button(
    "Generate Match Reports"
)


# Generate reports
if generate_button:

    with st.spinner("Generating match reports..."):

        try:

            result = generate_ranked_reports(
                job_id=selected_job,
                top_k=top_k,
                weight=0.5
            )

            st.success(
                f"Match reports generated for {result['job_title']}."
            )

            st.subheader(
                f"Job: {result['job_title']} ({result['job_id']})"
            )

            st.caption(
                f"Selected Combined Weight: {result['weight']}"
            )

            st.metric(
                "Total Resumes Evaluated",
                result["total_resumes_evaluated"]
            )

            st.divider()

            st.subheader("Ranked Match Reports")

            for report in result["results"]:

                with st.expander(
                    f"Rank {report['rank']} | "
                    f"{report['resume_id']} | "
                    f"Combined Score: "
                    f"{report['combined_score']:.4f}"
                ):

                    col1, col2, col3 = st.columns(3)

                    col1.metric(
                        "Combined Score",
                        f"{report['combined_score']:.4f}"
                    )

                    col2.metric(
                        "Hybrid Score",
                        f"{report['hybrid_score']:.4f}"
                    )

                    col3.metric(
                        "Skill Coverage",
                        f"{report['skill_coverage_percentage']:.2f}%"
                    )

                    st.markdown("**Matched Skills**")

                    st.write(
                        ", ".join(report["matched_skills"])
                        or "None"
                    )

                    st.markdown("**Missing Skills**")

                    st.write(
                        ", ".join(report["missing_skills"])
                        or "None"
                    )

                    st.markdown("**Match Explanation**")

                    st.write(report["reason"])

        except Exception as error:

            st.error(f"Unable to generate reports: {error}")


else:

    st.info(
        "Select a job and number of results from the sidebar, "
        "then click Generate Match Reports."
    )