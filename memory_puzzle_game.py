import tkinter as tk
import random
import time

# Window setup
root = tk.Tk()
root.title("Memory Puzzle Game")
root.geometry("400x450")

# Game variables
cards = list(range(1,9)) * 2
random.shuffle(cards)

buttons = []
first_card = None
second_card = None
matches = 0
moves = 0
start_time = time.time()

# Timer label
timer_label = tk.Label(root, text="Time: 0", font=("Arial", 14))
timer_label.pack()

# Move counter
move_label = tk.Label(root, text="Moves: 0", font=("Arial", 14))
move_label.pack()

frame = tk.Frame(root)
frame.pack()

def update_timer():
    elapsed = int(time.time() - start_time)
    timer_label.config(text=f"Time: {elapsed}")
    root.after(1000, update_timer)

def click_card(index):
    global first_card, second_card, moves

    if buttons[index]["text"] != "":
        return

    buttons[index]["text"] = cards[index]

    if first_card is None:
        first_card = index
    else:
        second_card = index
        moves += 1
        move_label.config(text=f"Moves: {moves}")
        root.after(500, check_match)

def check_match():
    global first_card, second_card, matches

    if cards[first_card] == cards[second_card]:
        matches += 1
        if matches == 8:
            win_game()
    else:
        buttons[first_card]["text"] = ""
        buttons[second_card]["text"] = ""

    reset_turn()

def reset_turn():
    global first_card, second_card
    first_card = None
    second_card = None

def win_game():
    win = tk.Label(root, text="🎉 You Won!", font=("Arial", 18))
    win.pack()

def restart_game():
    global cards, matches, moves, start_time
    cards = list(range(1,9)) * 2
    random.shuffle(cards)
    matches = 0
    moves = 0
    start_time = time.time()
    move_label.config(text="Moves: 0")
    
    for btn in buttons:
        btn.config(text="")

restart_btn = tk.Button(root, text="Restart Game", command=restart_game)
restart_btn.pack(pady=5)

# Create card buttons
for i in range(16):
    btn = tk.Button(frame, text="", width=6, height=3,
                    command=lambda i=i: click_card(i))
    btn.grid(row=i//4, column=i%4)
    buttons.append(btn)

update_timer()

root.mainloop()
