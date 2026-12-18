from services.interview_engine import generate_ai_response


def analyze_performance(evaluations, job_role):

    interview_details = ""

    for index, item in enumerate(evaluations, start=1):

        interview_details += f"""
        Question {index}: {item['question']}

        Candidate Answer: {item['answer']}

        AI Evaluation: {item['evaluation']}

        """

    prompt = f"""
    You are an experienced placement interview evaluator.

    Analyze the candidate's complete interview performance.

    Job Role: {job_role}

    Interview Details:
    {interview_details}

    Provide the following:

    1. Overall Interview Score out of 10.
    2. Overall Performance Summary.
    3. Candidate's Strengths.
    4. Areas Requiring Improvement.
    5. A Personalized 7-Day Improvement Plan.

    Instructions:
    - Evaluate all answers together.
    - Identify technical and communication skills.
    - Give constructive feedback.
    - Make the improvement plan practical for a college student.
    - Use clear headings and numbered points.
    """

    analysis = generate_ai_response(prompt)

    return analysis