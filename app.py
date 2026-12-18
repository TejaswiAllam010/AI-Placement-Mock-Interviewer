import streamlit as st

# Page Configuration
st.set_page_config(
    page_title="AI Placement Mock Interviewer",
    page_icon="🎯",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
.main-title {
    text-align: center;
    font-size: 42px;
    font-weight: bold;
    margin-bottom: 10px;
}
.subtitle {
    text-align: center;
    font-size: 19px;
    color: gray;
}
.feature-card {
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #d9d9d9;
    text-align: center;
    min-height: 150px;
}
</style>
""", unsafe_allow_html=True)

# Homepage Header
st.markdown(
    '<div class="main-title">🎯 AI Placement Mock Interviewer</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Prepare. Practice. Perform.</div>',
    unsafe_allow_html=True
)

st.write("")
st.divider()

# Welcome Section
st.header("Welcome to Your AI Interview Preparation Platform!")

st.write(
    "Get ready for your placement interviews with personalized "
    "AI-powered mock interviews. Practice answering questions, "
    "receive instant feedback, and improve your interview skills."
)

st.info(
    "🚀 Build confidence, strengthen your technical knowledge, "
    "and prepare yourself for placement success!"
)

# Features Section
st.subheader("✨ What You Can Do")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="feature-card">
        <h2>📄</h2>
        <h4>Resume-Based Questions</h4>
        <p>Get interview questions based on your resume and skills.</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="feature-card">
        <h2>🤖</h2>
        <h4>AI-Powered Evaluation</h4>
        <p>Receive feedback and scores for your answers.</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="feature-card">
        <h2>📊</h2>
        <h4>Performance Analysis</h4>
        <p>Understand your strengths and areas for improvement.</p>
    </div>
    """, unsafe_allow_html=True)

st.write("")
st.divider()

# Getting Started
st.subheader("🎤 Ready to Start?")

st.write(
    "Navigate to the Interview page from the sidebar "
    "and begin your personalized mock interview!"
)

st.success("Your placement preparation journey starts here!")