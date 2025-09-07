import tkinter as tk
from tkinter import messagebox
import random

class NumberGuessingGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Number Guessing Game")
        self.root.geometry("500x400")
        self.root.resizable(False, False)
        self.root.config(bg="#f0f8ff")

        self.number_to_guess = random.randint(1, 100)
        self.attempts = 0
        self.guess_history = []

        self.create_widgets()

    def create_widgets(self):
        # Title
        self.title_label = tk.Label(
            self.root, text="🎯 Guess the Number (1-100)", font=("Comic Sans MS", 18, "bold"), bg="#f0f8ff"
        )
        self.title_label.pack(pady=20)

        # Input
        self.input_entry = tk.Entry(self.root, font=("Arial", 16), width=10, justify='center')
        self.input_entry.pack(pady=10)

        # Guess button
        self.guess_button = tk.Button(
            self.root, text="Guess", font=("Arial", 14), bg="#4caf50", fg="white", command=self.check_guess
        )
        self.guess_button.pack(pady=5)

        # Result label
        self.result_label = tk.Label(self.root, text="", font=("Arial", 14), bg="#f0f8ff")
        self.result_label.pack(pady=10)

        # Guess history label
        self.history_label = tk.Label(self.root, text="Your Guesses: ", font=("Arial", 12), bg="#f0f8ff")
        self.history_label.pack(pady=10)

        # Restart button
        self.reset_button = tk.Button(
            self.root, text="Restart Game", font=("Arial", 12), bg="#f44336", fg="white", command=self.restart_game
        )
        self.reset_button.pack(pady=10)

    def check_guess(self):
        guess = self.input_entry.get()
        if not guess.isdigit():
            messagebox.showwarning("Invalid Input", "Please enter a valid number!")
            return

        guess = int(guess)
        self.attempts += 1
        self.guess_history.append(guess)
        self.update_history()

        if guess < self.number_to_guess:
            self.result_label.config(text="🔻 Too low! Try again.", fg="blue")
        elif guess > self.number_to_guess:
            self.result_label.config(text="🔺 Too high! Try again.", fg="orange")
        else:
            messagebox.showinfo("🎉 Congratulations!", f"You guessed it in {self.attempts} attempts!")
            self.restart_game()

    def update_history(self):
        history_text = "Your Guesses: " + ", ".join(map(str, self.guess_history))
        self.history_label.config(text=history_text)

    def restart_game(self):
        self.number_to_guess = random.randint(1, 100)
        self.attempts = 0
        self.guess_history = []
        self.input_entry.delete(0, tk.END)
        self.result_label.config(text="")
        self.history_label.config(text="Your Guesses: ")

if __name__ == "__main__":
    root = tk.Tk()
    game = NumberGuessingGame(root)
    root.mainloop()
