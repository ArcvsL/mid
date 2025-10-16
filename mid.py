import tkinter as tk

root = tk.Tk()
root.title("메모장")

label = tk.Label(root, text="메모장을 만들어봐요", padx=50, pady=50)
label.pack()

root.mainloop()
