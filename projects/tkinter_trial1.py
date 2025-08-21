import tkinter as tk


def on_submit():
    password = entry.get()
    print(f"your password is, {password}!")

root = tk.Tk()
root.title("Simple Tkinter Frontend")
root.geometry("300x150")

label = tk.Label(root, text="Enter your name:")
label.pack()

entry = tk.Entry(root)
entry.pack()

button = tk.Button(root, text="Submit", command=on_submit)
button.pack()

root.mainloop()
