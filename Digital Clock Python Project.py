import tkinter as tk
import time
root = tk.Tk()
root.title("Digital Clock")
root.geometry("400x200")
root.configure(bg="black")

def update_time():
    current_time = time.strftime("%H:%M:%S")
    label.configure(text=current_time)
    root.after(1000, update_time)

label=tk.Label(
    root,
    font=("Arial", 45,"bold"),
    bg="black",
    fg="white",
)
label.pack(anchor="center",pady=15)
update_time()
root.mainloop()