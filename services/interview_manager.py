class InterviewManager:

    def __init__(self, questions):

        # Store interview questions
        self.questions = questions

        # Track current question
        self.current_question_index = 0

        # Store candidate answers
        self.answers = []

    def get_current_question(self):

        if self.current_question_index < len(self.questions):
            return self.questions[self.current_question_index]

        return None

    def submit_answer(self, answer):

        if self.current_question_index < len(self.questions):

            self.answers.append(answer)

            self.current_question_index += 1

    def is_interview_complete(self):

        return self.current_question_index >= len(self.questions)

    def get_progress(self):

        return {
            "total_questions": len(self.questions),
            "answered_questions": len(self.answers),
            "remaining_questions": len(self.questions) - len(self.answers)
        }