import tkinter as tk
root = tk.Tk()
entry = tk.Entry(root)
entry.pack()
def show():
    print(entry.get())
button = tk.Button(root, text="submit", command= show)
button.pack()
root.mainloop()