# ai_assistant.py

class AIAssistant:
    def give_hint(self, question):
        return f"The answer starts with: '{question.answer[0]}'"

    def adjust_difficulty(self, questions, score):
        if score < 3:
            return [q for q in questions if q.difficulty == "easy"]
        elif score < 6:
            return [q for q in questions if q.difficulty == "medium"]
        else:
            return [q for q in questions if q.difficulty == "hard"]
