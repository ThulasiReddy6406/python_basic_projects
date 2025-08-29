# quiz.py

class Quiz:
    def __init__(self, questions):
        self.questions = questions
        self.score = 0
        self.current_index = 0

    def has_more_questions(self):
        return self.current_index < len(self.questions)

    def get_next_question(self):
        question = self.questions[self.current_index]
        self.current_index += 1
        return question

    def check_answer(self, question, user_answer):
        if question.is_correct(user_answer):
            self.score += 1
            return True
        return False
