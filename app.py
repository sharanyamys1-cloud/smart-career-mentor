import streamlit as st
from modules.recommender import recommend_career
from modules.roadmap import get_missing_skills
from modules.database import create_table, save_to_db

# Create database table
create_table()

# Page config
st.set_page_config(
    page_title="Smart Career Mentor",
    page_icon="🎓",
    layout="wide"
)

# Title
st.title("🎓 Smart Career Mentor using Agentic AI")
st.subheader("AI-powered Career Guidance for Students")

st.markdown("---")

# Sidebar
st.sidebar.header("📌 About Project")
st.sidebar.info(
    """
    This project helps students:
    - Discover suitable careers
    - Analyze skill gaps
    - Get a learning roadmap
    - Save recommendation history
    """
)

# Main section
st.header("🧠 Enter Your Details")

name = st.text_input("Enter your name")
interest = st.text_input("Enter your area of interest (Example: AI, Web, Cloud, Security)")
skills = st.text_area("Enter your current skills (comma separated)\nExample: Python, HTML, CSS")

if st.button("🚀 Get Career Recommendation"):
    if name and interest and skills:
        result = recommend_career(skills, interest)

        if result is not None:
            missing_skills = get_missing_skills(skills, result["Skills"])

            # Save data
            save_to_db(name, interest, skills, result["Career"])

            st.success(f"🎯 Recommended Career for {name}: {result['Career']}")

            st.subheader("📖 Career Description")
            st.write(result["Description"])

            st.subheader("🛠 Required Skills")
            st.write(result["Skills"])

            st.subheader("⚠ Skill Gap Analysis")
            if missing_skills:
                for skill in missing_skills:
                    st.write(f"- {skill.title()}")
            else:
                st.write("✅ You already have all major skills for this career!")

            st.subheader("🗺 Learning Roadmap")
            st.info(result["Roadmap"])

            st.subheader("🤖 Agentic AI Suggestion")
            st.write(
                f"Based on your interest in **{interest}** and your current skills, "
                f"the system intelligently recommends **{result['Career']}** as the best-fit career path."
            )

        else:
            st.error("No suitable career found.")
    else:
        st.warning("Please fill all fields.")