import tkinter as tk
from tkinter import messagebox
import random
import string

target_alphabet = random.choice(string.ascii_uppercase)
attempts_left = 6
guess_history = []

def check_guess(event=None):
    global attempts_left, target_alphabet, guess_history
    
    guess = entry.get().upper().strip()
    entry.delete(0, tk.END)

    if len(guess) != 1 or guess not in string.ascii_uppercase:
        hint_label.config(text="⚠️ ERROR: Enter a single letter (A-Z)!", fg="#ff4d4d")
        return

    if guess in guess_history:
        hint_label.config(text=f"⚠️ You already tried '{guess}'!", fg="#ffcc00")
        return

    attempts_left -= 1
    guess_history.append(guess)
    
    attempts_display.config(text=f"ATTEMPTS LEFT: {attempts_left}")
    history_display.config(text=f"HISTORY: {', '.join(guess_history)}")

    if guess == target_alphabet:
        hint_label.config(text=f"WINNER! The letter was '{target_alphabet}'", fg="#4ecca3")
        messagebox.showinfo("VICTORY", f"Fantastic! '{target_alphabet}' is correct.")
        reset_game()
    elif attempts_left == 0:
        hint_label.config(text=f"GAME OVER! It was '{target_alphabet}'", fg="#e94560")
        messagebox.showerror("LOST", f"Out of attempts! The letter was {target_alphabet}")
        reset_game()
    else:
        if guess < target_alphabet:
            hint_label.config(text=f"NO! '{guess}' is TOO LOW.", fg="#00d4ff")
        else:
            hint_label.config(text=f"NO! '{guess}' is TOO HIGH.", fg="#00d4ff")

def reset_game():
    global target_alphabet, attempts_left, guess_history
    target_alphabet = random.choice(string.ascii_uppercase)
    attempts_left = 6
    guess_history = []
    attempts_display.config(text=f"ATTEMPTS LEFT: {attempts_left}")
    history_display.config(text="HISTORY: ")
    hint_label.config(text="New Game! Guess a letter (A-Z)...", fg="#ffffff")

window = tk.Tk()
window.title("ALPHA QUEST")
window.geometry("450x650")
window.configure(bg="#0f172a")

title_label = tk.Label(
    window, text="ALPHA QUEST", font=("Courier", 35, "bold"),
    fg="#38bdf8", bg="#0f172a", pady=30
)
title_label.pack()

attempts_display = tk.Label(
    window, text=f"ATTEMPTS LEFT: {attempts_left}",
    font=("Arial", 14, "bold"), fg="#f43f5e", bg="#1e293b",
    padx=20, pady=10
)
attempts_display.pack(pady=10)

hint_label = tk.Label(
    window, text="I'm thinking of a letter...",
    font=("Verdana", 11), fg="#cbd5e1", bg="#0f172a", pady=20
)
hint_label.pack()

entry = tk.Entry(
    window, font=("Impact", 45), width=3, justify="center",
    bg="#1e293b", fg="#38bdf8", borderwidth=2, relief="solid"
)
entry.pack(pady=10)
entry.bind("<Return>", check_guess)
entry.focus_set()

guess_button = tk.Button(
    window, text="CHECK LETTER", command=check_guess,
    font=("Arial", 12, "bold"), bg="#38bdf8", fg="#0f172a",
    width=20, height=2, cursor="hand2"
)
guess_button.pack(pady=20)

history_display = tk.Label(
    window, text="HISTORY: ", font=("Consolas", 12, "bold"),
    fg="#94a3b8", bg="#0f172a", wraplength=400
)
history_display.pack(pady=20)

window.mainloop()