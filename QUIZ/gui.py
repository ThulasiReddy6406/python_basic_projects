# gui.py

import tkinter as tk
from tkinter import messagebox
from voice_helper import speak, listen
from explain_bot import explain_answer
from datetime import datetime

class QuizGUI:
    def __init__(self, quiz, ai):
        self.quiz = quiz
        self.ai = ai
        self.window = tk.Tk()
        self.window.title("AI Quiz Game")
        self.window.geometry("500x400")
        self.window.config(bg="#f7f7f7")

        self.question_label = tk.Label(self.window, text="", wraplength=400, font=("Arial", 14), bg="#f7f7f7")
        self.question_label.pack(pady=20)

        self.var = tk.StringVar()
        self.options = []
        for i in range(4):
            btn = tk.Radiobutton(self.window, text="", variable=self.var, value="", font=("Arial", 12), bg="#f7f7f7")
            btn.pack(anchor="w", padx=40, pady=5)
            self.options.append(btn)

        self.hint_btn = tk.Button(self.window, text="💡 Hint", command=self.show_hint)
        self.hint_btn.pack(pady=10)

        self.submit_btn = tk.Button(self.window, text="Submit", command=self.check_answer)
        self.submit_btn.pack(pady=10)

        self.voice_btn = tk.Button(self.window, text="🎙️ Answer by Voice", command=self.voice_input)
        self.voice_btn.pack(pady=5)

        self.load_question()
        self.window.mainloop()

    def load_question(self):
        if self.quiz.has_more_questions():
            q = self.quiz.get_next_question()
            self.current_question = q
            self.var.set("")
            self.question_label.config(text=q.prompt)
            for i, opt in enumerate(q.options):
                self.options[i].config(text=opt, value=opt)
        else:
            self.show_result()

    def check_answer(self):
        answer = self.var.get()
        if answer == "":
            messagebox.showwarning("Wait", "Please select an answer.")
            return
        correct = self.quiz.check_answer(self.current_question, answer)
        if correct:
            speak("Correct!")
        else:
            speak(f"Wrong! The correct answer is {self.current_question.answer}")
            explanation = explain_answer(self.current_question)
            messagebox.showinfo("Explanation", explanation)
        self.save_score()
        self.quiz.questions = self.ai.adjust_difficulty(self.quiz.questions, self.quiz.score)
        self.load_question()

    def show_hint(self):
        hint = self.ai.give_hint(self.current_question)
        speak(hint)
        messagebox.showinfo("Hint", hint)

    def voice_input(self):
        spoken = listen()
        for opt in self.current_question.options:
            if opt.lower() in spoken.lower():
                self.var.set(opt)
                break

    def show_result(self):
        score_msg = f"🏁 Quiz Over!\nScore: {self.quiz.score} / {self.quiz.current_index}"
        messagebox.showinfo("Result", score_msg)
        speak("Quiz Completed. Well done.")
        self.window.destroy()

    def save_score(self):
        with open("scores.txt", "a") as file:
            file.write(f"{datetime.now()} - Score: {self.quiz.score}/{self.quiz.current_index}\n")
