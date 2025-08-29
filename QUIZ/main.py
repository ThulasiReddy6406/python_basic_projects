# ✅ main.py (Entry point for your Advanced Quiz Game)
from quiz import Quiz
from question import Question
from ai_assistant import AIAssistant
from gui import QuizGUI
import os
import json

# Load questions based on topic from data/*.json
def load_questions_from_topic(topic):
    path = f"data/{topic}.json"
    if not os.path.exists(path):
        print("\u274C Topic file not found. Check if data folder and file exist.")
        return []

    with open(path, "r") as f:
        data = json.load(f)

    return [
        Question(
            q["prompt"],
            q["options"],
            q["answer"],
            q["difficulty"],
            q.get("explanation", "")
        ) for q in data
    ]

def main():
    print("\n\U0001F389 WELCOME TO ADVANCED AI QUIZ GAME \U0001F4BB")
    print("\U0001F4DA Available topics: gk, python, science")
    topic = input("\n\U0001F4AC Enter a topic to begin: ").strip().lower()

    questions = load_questions_from_topic(topic)
    if not questions:
        return

    quiz = Quiz(questions)
    ai = AIAssistant()
    QuizGUI(quiz, ai)  # Start GUI-based quiz

if __name__ == "__main__":
    main()
