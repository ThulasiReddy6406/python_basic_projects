# explain_bot.py

def explain_answer(question):
    return question.explanation or f"The answer is '{question.answer}' because it's the correct choice based on the topic."
