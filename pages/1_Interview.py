import streamlit as st

from services.answer_evaluator import evaluate_answer
from services.question_generator import generate_interview_questions
from services.interview_manager import InterviewManager
from services.performance_analyzer import analyze_performance

from utils.resume_parser import extract_resume_text
from utils.pdf_generator import generate_interview_report


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Mock Interview",
    page_icon="🎤",
    layout="wide"
)


# ==========================================
# APPLICATION TITLE
# ==========================================

st.title("🎤 AI Placement Mock Interview")

st.write("Set up your personalized placement interview.")

st.divider()


# ==========================================
# CANDIDATE DETAILS
# ==========================================

st.subheader("1. Candidate Details")

col1, col2, col3 = st.columns(3)

with col1:
    student_name = st.text_input("Enter your name")

with col2:
    job_role = st.selectbox(
        "Select your job role",
        [
            "Python Developer",
            "Machine Learning Engineer",
            "Data Scientist",
            "Web Developer",
            "AI Engineer"
        ]
    )

with col3:
    interview_type = st.selectbox(
        "Select interview type",
        ["Technical", "HR"]
    )


# ==========================================
# RESUME UPLOAD
# ==========================================

st.subheader("2. Upload Your Resume")

with st.container(border=True):

    st.markdown("### 📄 Upload Your Resume")

    st.write(
        "Upload your latest resume in PDF format. "
        "The AI will analyze your skills and projects "
        "to generate personalized interview questions."
    )

    uploaded_resume = st.file_uploader(
        "Choose your resume (PDF)",
        type=["pdf"],
        help="Only PDF files are accepted."
    )

    if uploaded_resume is not None:
        st.success("Resume uploaded successfully! ✅")


# ==========================================
# START INTERVIEW
# ==========================================

if st.button(
    "🚀 Start Interview Preparation",
    use_container_width=True
):

    if not student_name.strip():

        st.warning("Please enter your name.")

    elif uploaded_resume is None:

        st.warning("Please upload your resume.")

    else:

        try:

            with st.spinner(
                "Reading resume and generating questions..."
            ):

                resume_text = extract_resume_text(uploaded_resume)

                if not resume_text.strip():
                    st.error("No readable text found in the PDF.")
                    st.stop()

                questions_text = generate_interview_questions(
                    job_role,
                    interview_type,
                    resume_text
                )

                questions = [
                    line.strip()
                    for line in questions_text.splitlines()
                    if line.strip()
                ]

                if not questions:
                    st.error(
                        "No interview questions were generated. "
                        "Please try again."
                    )
                    st.stop()

                # Initialize Interview Manager
                st.session_state.questions = questions

                st.session_state.interview_manager = InterviewManager(
                    questions
                )

                # Save Candidate Details
                st.session_state.student_name = student_name
                st.session_state.job_role = job_role
                st.session_state.interview_type = interview_type

                # Initialize Interview Data
                st.session_state.interview_started = True
                st.session_state.evaluations = []
                st.session_state.pending_answers = {}

                st.session_state.pop("final_analysis", None)

            st.success("Interview questions generated successfully!")

            st.rerun()

        except Exception as e:

            st.error(
                "Unable to generate interview questions. "
                "Please try again later."
            )

            st.caption(str(e))


# ==========================================
# INTERVIEW SECTION
# ==========================================

if st.session_state.get("interview_started", False):

    st.divider()

    st.subheader("3. Your Interview")

    manager = st.session_state.interview_manager


    # ======================================
    # INTERVIEW PROGRESS
    # ======================================

    progress = manager.get_progress()

    total = progress["total_questions"]
    answered = progress["answered_questions"]
    remaining = progress["remaining_questions"]

    # Progress Metrics
    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Total Questions", total)

    with col2:
        st.metric("Completed", answered)

    with col3:
        st.metric("Remaining", remaining)

    # Progress Bar
    st.progress(
        answered / total if total > 0 else 0
    )

    st.caption(
        f"You have completed {answered} out of {total} questions."
    )

    st.divider()


    # ======================================
    # DISPLAY CURRENT QUESTION
    # ======================================

    if not manager.is_interview_complete():

        question_number = manager.current_question_index + 1

        question = manager.get_current_question()

        # Professional Question Card
        with st.container(border=True):

            st.markdown(
                f"### 🎤 Question {question_number} "
                f"of {len(manager.questions)}"
            )

            st.divider()

            st.markdown("#### Your Interview Question")

            st.write(question)

            st.caption(
                "💡 Take your time and provide a clear, "
                "well-structured answer."
            )


        # Restore Answer if Evaluation Previously Failed
        previous_answer = st.session_state.pending_answers.get(
            question_number,
            ""
        )

        # Answer Submission Form
        with st.form(key=f"answer_form_{question_number}"):

            answer = st.text_area(
                "Enter your answer:",
                value=previous_answer,
                height=150
            )

            submitted = st.form_submit_button(
                "Submit Answer",
                use_container_width=True
            )


        # Evaluate Submitted Answer
        if submitted:

            if not answer.strip():

                st.warning("Please enter your answer.")

            else:

                # Save Answer Before Calling Gemini
                st.session_state.pending_answers[
                    question_number
                ] = answer

                try:

                    with st.spinner(
                        "AI is evaluating your answer..."
                    ):

                        evaluation = evaluate_answer(
                            question,
                            answer,
                            st.session_state.job_role
                        )

                        # Save Evaluation
                        st.session_state.evaluations.append({
                            "question": question,
                            "answer": answer,
                            "evaluation": evaluation
                        })

                        # Move to Next Question
                        manager.submit_answer(answer)

                        # Remove Successfully Evaluated Answer
                        st.session_state.pending_answers.pop(
                            question_number,
                            None
                        )

                    st.success("Answer evaluated successfully!")

                    st.rerun()

                except Exception as e:

                    st.error(
                        "Gemini is temporarily unavailable. "
                        "Your answer has been saved."
                    )

                    st.warning(
                        "Please click Submit Answer again later "
                        "to retry the evaluation."
                    )

                    st.caption(str(e))


    # ======================================
    # INTERVIEW COMPLETED
    # ======================================

    else:

        st.success(
            "🎉 Congratulations! You completed your interview."
        )

        st.write(
            "All interview questions have been answered."
        )


        # ==================================
        # FINAL PERFORMANCE ANALYSIS
        # ==================================

        if st.button(
            "📊 Generate Final Performance Analysis",
            use_container_width=True
        ):

            try:

                with st.spinner(
                    "Analyzing your interview performance..."
                ):

                    analysis = analyze_performance(
                        st.session_state.evaluations,
                        st.session_state.job_role
                    )

                    st.session_state.final_analysis = analysis

            except Exception as e:

                st.error(
                    "Unable to generate performance analysis. "
                    "Please try again later."
                )

                st.caption(str(e))


        # ==================================
        # DISPLAY FINAL ANALYSIS
        # ==================================

        if "final_analysis" in st.session_state:

            st.divider()

            with st.container(border=True):

                st.markdown("### 📊 Your Overall Performance")

                st.markdown(
                    st.session_state.final_analysis
                )


            # ==================================
            # GENERATE PDF REPORT
            # ==================================

            try:

                pdf_file = generate_interview_report(
                    st.session_state.student_name,
                    st.session_state.job_role,
                    "See detailed analysis",
                    st.session_state.final_analysis
                )

                st.download_button(
                    label="📥 Download Interview Report",
                    data=pdf_file,
                    file_name="AI_Placement_Interview_Report.pdf",
                    mime="application/pdf",
                    use_container_width=True
                )

            except Exception as e:

                st.error("Unable to generate the PDF report.")

                st.caption(str(e))


        # ==================================
        # RESET / NEW INTERVIEW
        # ==================================

        if st.button(
            "🔄 Start a New Interview",
            use_container_width=True
        ):

            keys_to_clear = [
                "questions",
                "interview_manager",
                "student_name",
                "job_role",
                "interview_type",
                "interview_started",
                "evaluations",
                "pending_answers",
                "final_analysis"
            ]

            for key in keys_to_clear:
                st.session_state.pop(key, None)

            st.rerun()


    # ======================================
    # DISPLAY PREVIOUS ANSWER EVALUATIONS
    # ======================================

    if st.session_state.evaluations:

        st.divider()

        st.subheader("📝 Your Answer Evaluations")

        for index, item in enumerate(
            st.session_state.evaluations,
            start=1
        ):

            with st.expander(
                f"Question {index} - AI Feedback"
            ):

                st.write(
                    "**Question:**",
                    item["question"]
                )

                st.write(
                    "**Your Answer:**",
                    item["answer"]
                )

                st.write("**AI Evaluation:**")

                st.markdown(item["evaluation"])