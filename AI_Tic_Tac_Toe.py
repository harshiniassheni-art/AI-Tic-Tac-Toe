import tkinter as tk
from tkinter import messagebox
from math import inf

HUMAN = "X"
AI = "O"

board = [""] * 9
scores = {"YOU": 0, "AI": 0, "DRAW": 0}
buttons = []

WIN_LINES = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),
    (0, 3, 6), (1, 4, 7), (2, 5, 8),
    (0, 4, 8), (2, 4, 6)
]


def check_winner():
    for a, b, c in WIN_LINES:
        if board[a] and board[a] == board[b] == board[c]:
            return board[a]
    if "" not in board:
        return "Draw"
    return None


def minimax(is_maximizing, alpha, beta):
    result = check_winner()
    if result == AI:
        return 1
    if result == HUMAN:
        return -1
    if result == "Draw":
        return 0

    if is_maximizing:
        best_score = -inf
        for i in range(9):
            if board[i] == "":
                board[i] = AI
                score = minimax(False, alpha, beta)
                board[i] = ""
                best_score = max(best_score, score)
                alpha = max(alpha, best_score)
                if beta <= alpha:
                    break
        return best_score
    else:
        best_score = inf
        for i in range(9):
            if board[i] == "":
                board[i] = HUMAN
                score = minimax(True, alpha, beta)
                board[i] = ""
                best_score = min(best_score, score)
                beta = min(beta, best_score)
                if beta <= alpha:
                    break
        return best_score


def best_move():
    move = None
    best_score = -inf
    for i in range(9):
        if board[i] == "":
            board[i] = AI
            score = minimax(False, -inf, inf)
            board[i] = ""
            if score > best_score:
                best_score = score
                move = i
    return move


def update_board():
    for i, button in enumerate(buttons):
        button.config(text=board[i])


def update_score():
    score_label.config(
        text=f"YOU: {scores['YOU']}    AI: {scores['AI']}    DRAW: {scores['DRAW']}"
    )


def finish_round(result):
    if result == HUMAN:
        scores["YOU"] += 1
        message = "You win!"
    elif result == AI:
        scores["AI"] += 1
        message = "AI wins!"
    else:
        scores["DRAW"] += 1
        message = "It's a Draw!"

    update_score()
    update_board()
    messagebox.showinfo("Game Over", message)
    reset_board()


def play_move(index):
    if board[index] != "" or check_winner() is not None:
        return

    board[index] = HUMAN
    update_board()
    result = check_winner()
    if result:
        finish_round(result)
        return

    status_label.config(text="AI is thinking...")
    root.after(300, ai_turn)


def ai_turn():
    move = best_move()
    if move is not None:
        board[move] = AI
    update_board()

    result = check_winner()
    if result:
        finish_round(result)
    else:
        status_label.config(text="Your turn! Select a box.")


def reset_board():
    for i in range(9):
        board[i] = ""
    update_board()
    status_label.config(text="Your turn! Select a box.")


def reset_scores():
    for key in scores:
        scores[key] = 0
    update_score()
    reset_board()


root = tk.Tk()
root.title("AI Tic Tac Toe")
root.configure(bg="#101827")
root.resizable(False, False)

title = tk.Label(
    root, text="TIC TAC TOE", font=("Arial", 24, "bold"),
    fg="white", bg="#101827"
)
title.pack(pady=(18, 5))

algorithm_label = tk.Label(
    root, text="MINIMAX + ALPHA-BETA PRUNING",
    font=("Arial", 10), fg="#cbd5e1", bg="#101827"
)
algorithm_label.pack(pady=5)

score_label = tk.Label(
    root, text="", font=("Arial", 12, "bold"),
    fg="#facc15", bg="#101827"
)
score_label.pack(pady=12)
update_score()

status_label = tk.Label(
    root, text="Your turn! Select a box.",
    font=("Arial", 11), fg="white", bg="#101827"
)
status_label.pack(pady=8)

board_frame = tk.Frame(root, bg="#101827")
board_frame.pack(padx=15, pady=10)

for i in range(9):
    button = tk.Button(
        board_frame, text="", font=("Arial", 28, "bold"),
        width=4, height=2, bg="#334155", fg="white",
        activebackground="#475569", relief="flat",
        command=lambda index=i: play_move(index)
    )
    button.grid(row=i // 3, column=i % 3, padx=4, pady=4)
    buttons.append(button)

controls = tk.Frame(root, bg="#101827")
controls.pack(pady=15)

tk.Button(
    controls, text="Restart Game", command=reset_board,
    font=("Arial", 10, "bold"), bg="#2563eb", fg="white",
    padx=12, pady=7
).grid(row=0, column=0, padx=6)

tk.Button(
    controls, text="Reset Scores", command=reset_scores,
    font=("Arial", 10, "bold"), bg="#475569", fg="white",
    padx=12, pady=7
).grid(row=0, column=1, padx=6)

root.mainloop()
