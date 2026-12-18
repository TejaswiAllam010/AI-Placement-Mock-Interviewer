from services.interview_engine import generate_ai_response


def generate_interview_questions(job_role, interview_type, resume_text):

    prompt = f"""
    You are an experienced placement interviewer.

    Generate 5 relevant interview questions based on these details:

    Job Role: {job_role}

    Interview Type: {interview_type}

    Candidate Resume:
    {resume_text}

    Instructions:
    1. Generate exactly 5 questions.
    2. Keep questions relevant to the selected job role.
    3. Consider the candidate's skills and projects.
    4. Make questions suitable for college placement interviews.
    5. Number the questions from 1 to 5.
    6. Do not provide answers.
    """

    questions = generate_ai_response(prompt)

    return questions