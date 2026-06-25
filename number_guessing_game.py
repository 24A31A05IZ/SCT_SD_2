import tkinter as tk
import random
from tkinter import messagebox

# Generate a random number
secret_number = random.randint(1, 100)
attempts = 0

# Function to check the guess
def check_guess():
    global attempts

    try:
        guess = int(entry_guess.get())
        attempts += 1

        if guess < secret_number:
            result.config(text="Too Low! Try Again.", fg="red")

        elif guess > secret_number:
            result.config(text="Too High! Try Again.", fg="red")

        else:
            result.config(
                text=f"🎉 Correct! You guessed it in {attempts} attempts.",
                fg="green"
            )

    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter a valid number.")
    entry_guess.delete(0, tk.END)

# Function to restart the game
def restart_game():
    global secret_number, attempts

    secret_number = random.randint(1, 100)
    attempts = 0

    entry_guess.delete(0, tk.END)

    result.config(
        text="Game Restarted! Guess Again.",
        fg="blue"
    )

# Main Window
root = tk.Tk()
root.title("Number Guessing Game")
root.geometry("500x450")
root.configure(bg="#f0f8ff")
root.resizable(False, False)

# Title
title = tk.Label(
    root,
    text="Number Guessing Game",
    font=("Arial", 20, "bold"),
    fg="navy",
    bg="#f0f8ff"
)
title.pack(pady=20)

# Instruction
instruction = tk.Label(
    root,
    text="Guess a number between 1 and 100",
    font=("Arial", 12),
    bg="#f0f8ff"
)
instruction.pack()

# Entry
entry_guess = tk.Entry(
    root,
    font=("Arial", 16),
    justify="center",
    width=15
)
entry_guess.pack(pady=15)

# Guess Button
guess_button = tk.Button(
    root,
    text="Guess",
    font=("Arial", 12, "bold"),
    width=12,
    command=check_guess
)
guess_button.pack(pady=10)

# Restart Button
restart_button = tk.Button(
    root,
    text="Restart",
    font=("Arial", 12, "bold"),
    width=12,
    command=restart_game
)
restart_button.pack()

# Result Label
result = tk.Label(
    root,
    text="Result will appear here",
    font=("Arial", 14, "bold"),
    bg="#f0f8ff"
)
result.pack(pady=25)

root.mainloop()