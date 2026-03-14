import tkinter as tk
import threading
from main import main

def start_assistant():
    thread = threading.Thread(target=main)
    thread.start()

root = tk.Tk()
root.title("AI Voice Assistant")
root.geometry("400x300")

title = tk.Label(root, text="AI Voice Assistant", font=("Arial", 18))
title.pack(pady=20)

status = tk.Label(root, text="Status: Idle", font=("Arial", 12))
status.pack(pady=10)

start_button = tk.Button(root, text="Start Assistant", command=start_assistant)
start_button.pack(pady=10)

exit_button = tk.Button(root, text="Exit", command=root.destroy)
exit_button.pack(pady=10)

root.mainloop()