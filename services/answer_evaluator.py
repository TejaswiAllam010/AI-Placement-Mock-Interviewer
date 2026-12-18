from services.interview_engine import generate_ai_response


def evaluate_answer(question, answer, job_role):

    prompt = f"""
    You are an experienced technical interviewer.

    Evaluate the candidate's answer based on the following details:

    Job Role: {job_role}

    Interview Question: {question}

    Candidate's Answer: {answer}

    Evaluate the answer and provide:

    1. Score out of 10
    2. Strengths of the answer
    3. Missing points or mistakes
    4. Suggestions for improvement
    5. A better sample answer

    Keep the feedback clear, constructive, and suitable
    for a college student preparing for placements.
    """

    evaluation = generate_ai_response(prompt)

    return evaluation