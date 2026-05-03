import streamlit as st
from src.analyzer import GapAnalyzer
import tempfile
import os

st.set_page_config(page_title="Resume Analyzer", layout="centered")

st.markdown("""
<style>
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    .stApp {
        background-color: white;
        color: black;
    }
    .stMarkdown {color: black;}
    h1, h2, h3, p {color: black !important;}
</style>
""", unsafe_allow_html=True)

st.title("AI Resume Analyzer")
st.write("Upload your resume and job description to analyze skill gaps")

uploaded_file = st.file_uploader("Upload Resume", type=['pdf', 'docx'])
job_text = st.text_area("Job Description", height=200, placeholder="Paste job description here...")

if st.button("Analyze"):
    if not uploaded_file:
        st.error("Please upload a resume file")
    elif not job_text:
        st.error("Please paste a job description")
    else:
        try:
            # Save uploaded file
            suffix = os.path.splitext(uploaded_file.name)[1]
            with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
                tmp.write(uploaded_file.getvalue())
                tmp_path = tmp.name
            
            # Show progress
            with st.spinner("Analyzing your resume..."):
                # Run analysis
                analyzer = GapAnalyzer()
                report = analyzer.analyze(tmp_path, job_text)
            
            # Clean up temp file
            os.unlink(tmp_path)
            
            # Display results
            st.success("Analysis complete!")
            st.divider()
            
            # Match score
            score = report['match_results']['overall_score']
            st.subheader(f"Match Score: {score}%")
            
            if score >= 70:
                st.info("Great match! You're well qualified for this role.")
            elif score >= 50:
                st.info("Good match! Focus on a few missing skills to improve.")
            else:
                st.info("Consider upskilling in the recommended areas.")
            
            st.divider()
            
            # Two columns for skills
            col1, col2 = st.columns(2)
            
            with col1:
                st.write("**Skills You Have**")
                matched = report['match_results']['matched_skills']
                if matched:
                    for skill in sorted(matched):
                        st.write(f"✓ {skill}")
                else:
                    st.write("None found")
            
            with col2:
                st.write("**Skills You Need**")
                missing = report['match_results']['missing_skills']
                if missing:
                    count = 0
                    for skill in sorted(missing):
                        st.write(f"✗ {skill}")
                        count += 1
                        if count >= 10:
                            remaining = len(missing) - 10
                            if remaining > 0:
                                st.write(f"... and {remaining} more")
                            break
                else:
                    st.write("You have all required skills!")
            
            # Priority skills
st.divider()
st.write("**Top Priority Skills to Learn**")
if missing:
    priority_skills = sorted(missing)[:5]
    for i, skill in enumerate(priority_skills, 1):
        st.markdown(f"{i}. {skill}")
            else:
                st.write("None - you're all set!")
                
        except Exception as e:
            st.error(f"Error during analysis: {str(e)}")
            st.write("Details:", e)