# question.py

class Question:
    def __init__(self, prompt, options, answer, difficulty, explanation=""):
        self.prompt = prompt
        self.options = options
        self.answer = answer
        self.difficulty = difficulty
        self.explanation = explanation

    def is_correct(self, user_answer):
        return user_answer.strip().lower() == self.answer.strip().lower()
