
from tkinter import *
root = Tk()
root.title("TIC TAC TOE AI")

message_frame = Frame(root)
message_frame.pack()

button_frame = Frame(root)
button_frame.pack()

board = []
player = "X"
end_game = False


status_label = Label(message_frame, text=" ", font=("arial", 20), background="white", width=7)
status_label.grid(row=0, column=0)


def winningcheck(player):
    win_combos = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),  # rows
        (0, 3, 6), (1, 4, 7), (2, 5, 8),  # columns
        (0, 4, 8), (2, 4, 6)              # diagonals
    ]
    for a, b, c in win_combos:
        if board[a]["text"] == player and board[b]["text"] == player and board[c]["text"] == player:
            return True
    return False


def tiecheck():
    if winningcheck('X') or winningcheck('O'):
        return False
    for i in range(9):
        if board[i]["text"] == " ":
            return False
    return True


def minimax(board, depth, alpha, beta, is_maximizing):
    if winningcheck('X'):
        return depth - 10
    if winningcheck('O'):
        return 10 - depth
    if tiecheck():
        return 0

    if is_maximizing:
        best_value = -float('inf')
        for i in range(9):
            if board[i]["text"] == " ":
                board[i]["text"] = 'O'
                value = minimax(board, depth + 1, alpha, beta, False)
                board[i]["text"] = " "
                best_value = max(best_value, value)
                alpha = max(alpha, value)
                if beta <= alpha:
                    break
        return best_value
    else:
        best_value = float('inf')
        for i in range(9):
            if board[i]["text"] == " ":
                board[i]["text"] = 'X'
                value = minimax(board, depth + 1, alpha, beta, True)
                board[i]["text"] = " "
                best_value = min(best_value, value)
                beta = min(beta, value)
                if beta <= alpha:
                    break
        return best_value


def computer():
    global end_game
    if end_game:
        return

    best_score = -float('inf')
    best_move = None

    for spot in range(9):
        if board[spot]["text"] == " ":
            board[spot].config(text="O")
            score = minimax(board, 0, -float('inf'), float('inf'), False)
            board[spot].config(text=" ")
            if score > best_score:
                best_score = score
                best_move = spot

    if best_move is not None:
        board[best_move].config(text="O")

        if winningcheck("O"):
            status_label.config(text="O won", background="maroon")
            end_game = True
            return

        if tiecheck():
            status_label.config(text="Tied", background="SlateBlue1")
            end_game = True


def restart():
    global end_game
    end_game = False
    for b in board:
        b.config(text=" ", state=NORMAL)
    status_label.config(text=" ", background="white")


def main(button):
    global end_game
    if button["text"] == " " and not end_game:
        button.config(text="X")

        if winningcheck("X"):
            status_label.config(text="X won", background="green")
            end_game = True
            return

        if tiecheck():
            status_label.config(text="Tied", background="SlateBlue1")
            end_game = True
            return

        root.after(200, computer)



for row in range(3):
    for col in range(3):
        btn = Button(button_frame, text=" ", font=("arial", 40),
                     command=lambda b=len(board): main(board[b]),
                     background="SkyBlue2", foreground="white", width=3)
        btn.grid(row=row, column=col + 1)
        board.append(btn)

restart_button = Button(button_frame, text="Restart", font=("arial", 15),
                        background="gray", foreground="white", width=9, command=restart)
restart_button.grid(column=2, row=4)

root.mainloop()
