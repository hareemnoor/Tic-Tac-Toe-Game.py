import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("Tic Tac Toe")

current_player = "X"
buttons = []

# Check winner
def check_winner():
    win_combos = [
        (0,1,2), (3,4,5), (6,7,8),
        (0,3,6), (1,4,7), (2,5,8),
        (0,4,8), (2,4,6)
    ]

    for combo in win_combos:
        if (buttons[combo[0]]["text"] ==
            buttons[combo[1]]["text"] ==
            buttons[combo[2]]["text"] != ""):
            
            # Turn winning buttons GREEN
            for i in combo:
                buttons[i].config(bg="green", fg="white")

            root.after(500, lambda: messagebox.showinfo(
                "Winner",
                f"Player {buttons[combo[0]]['text']} wins!"
            ))
            root.after(800, reset_game)
            return

    # Draw
    if all(button["text"] != "" for button in buttons):
        messagebox.showinfo("Draw", "Match Draw!")
        reset_game()

# Button click
def button_click(index):
    global current_player

    if buttons[index]["text"] == "":
        buttons[index]["text"] = current_player
        check_winner()
        current_player = "O" if current_player == "X" else "X"

# Reset game
def reset_game():
    global current_player
    current_player = "X"
    for button in buttons:
        button.config(text="", bg="SystemButtonFace", fg="black")

# Create buttons
for i in range(9):
    btn = tk.Button(
        root,
        text="",
        font=("Arial", 24),
        width=5,
        height=2,
        command=lambda i=i: button_click(i)
    )
    btn.grid(row=i//3, column=i%3)
    buttons.append(btn)

root.mainloop()
