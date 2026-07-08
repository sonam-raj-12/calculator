import tkinter as tk

# ---------------- Functions ---------------- #

def press(value):
    current = display.get()
    display.delete(0, tk.END)
    display.insert(tk.END, current + str(value))

def clear():
    display.delete(0, tk.END)

def backspace():
    current = display.get()
    display.delete(0, tk.END)
    display.insert(0, current[:-1])

def calculate():
    try:
        result = eval(display.get())
        display.delete(0, tk.END)
        display.insert(0, result)
    except:
        display.delete(0, tk.END)
        display.insert(0, "Error")

# ---------------- Window ---------------- #

root = tk.Tk()
root.title("Calculator")
root.geometry("360x520")
root.configure(bg="#202124")
root.resizable(False, False)

# ---------------- Display ---------------- #

display = tk.Entry(
    root,
    font=("Arial", 24),
    bg="#303134",
    fg="white",
    justify="right",
    bd=0
)
display.pack(fill="x", padx=15, pady=15, ipady=15)

# ---------------- Buttons Layout ---------------- #

frame = tk.Frame(root, bg="#202124")
frame.pack()

buttons = [
    ["C", "⌫", "%", "/"],
    ["7", "8", "9", "*"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["0", ".", "=", ""]
]

for row in buttons:
    row_frame = tk.Frame(frame, bg="#202124")
    row_frame.pack()

    for text in row:

        if text == "":
            tk.Label(row_frame, width=6, bg="#202124").pack(side="left", padx=5, pady=5)
            continue

        bg = "#3C4043"

        if text in ["+", "-", "*", "/", "%"]:
            bg = "#FF9800"

        if text == "=":
            bg = "#4CAF50"

        if text == "C":
            bg = "#E53935"

        if text == "⌫":
            bg = "#616161"

        if text == "C":
            command = clear
        elif text == "⌫":
            command = backspace
        elif text == "=":
            command = calculate
        else:
            command = lambda t=text: press(t)

        tk.Button(
            row_frame,
            text=text,
            command=command,
            width=6,
            height=2,
            font=("Arial", 18),
            bg=bg,
            fg="white",
            relief="flat"
        ).pack(side="left", padx=5, pady=5)

# ---------------- Keyboard Support ---------------- #

def key(event):
    if event.char in "0123456789+-*/().%":
        press(event.char)
    elif event.keysym == "Return":
        calculate()
    elif event.keysym == "BackSpace":
        backspace()
    elif event.keysym == "Escape":
        clear()

root.bind("<Key>", key)

# ---------------- Run ---------------- #

root.mainloop()