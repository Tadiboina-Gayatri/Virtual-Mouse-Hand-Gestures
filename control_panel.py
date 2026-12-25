
import tkinter as tk
from tkinter import messagebox
import subprocess
import os

# Project folder
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Main virtual mouse file
MAIN_FILE = os.path.join(BASE_DIR, "main.py")

# Python executable from clean environment
PYTHON_EXE = os.path.join(
    BASE_DIR,
    "venv_clean",
    "Scripts",
    "python.exe"
)

# Store running process
mouse_process = None


def start_mouse():
    global mouse_process

    if mouse_process is not None and mouse_process.poll() is None:
        return

    if not os.path.exists(MAIN_FILE):
        messagebox.showerror("Error", "main.py file not found!")
        return

    if not os.path.exists(PYTHON_EXE):
        messagebox.showerror(
            "Error",
            "Python environment venv_clean not found!"
        )
        return

    try:
        mouse_process = subprocess.Popen(
            [PYTHON_EXE, MAIN_FILE],
            cwd=BASE_DIR
        )

        status_label.config(
            text="Status: RUNNING",
            fg="green"
        )

        start_button.config(state="disabled")
        stop_button.config(state="normal")

    except Exception as error:
        messagebox.showerror("Error", str(error))


def stop_mouse():
    global mouse_process

    if mouse_process is not None and mouse_process.poll() is None:
        mouse_process.terminate()
        mouse_process.wait(timeout=5)

    mouse_process = None

    status_label.config(
        text="Status: STOPPED",
        fg="red"
    )

    start_button.config(state="normal")
    stop_button.config(state="disabled")


def close_application():
    if mouse_process is not None and mouse_process.poll() is None:
        stop_mouse()

    window.destroy()


# Main window
window = tk.Tk()
window.title("Virtual Mouse Control Panel")
window.geometry("400x350")
window.resizable(False, False)
window.configure(bg="#20232A")

# Heading
title = tk.Label(
    window,
    text="VIRTUAL MOUSE",
    font=("Arial", 22, "bold"),
    fg="white",
    bg="#20232A"
)
title.pack(pady=25)

# Subtitle
subtitle = tk.Label(
    window,
    text="Hand Gesture Control System",
    font=("Arial", 11),
    fg="lightgray",
    bg="#20232A"
)
subtitle.pack(pady=5)

# Status
status_label = tk.Label(
    window,
    text="Status: STOPPED",
    font=("Arial", 14, "bold"),
    fg="red",
    bg="#20232A"
)
status_label.pack(pady=20)

# Start button
start_button = tk.Button(
    window,
    text="START VIRTUAL MOUSE",
    font=("Arial", 12, "bold"),
    bg="#28A745",
    fg="white",
    width=24,
    height=2,
    command=start_mouse
)
start_button.pack(pady=10)

# Stop button
stop_button = tk.Button(
    window,
    text="STOP VIRTUAL MOUSE",
    font=("Arial", 12, "bold"),
    bg="#DC3545",
    fg="white",
    width=24,
    height=2,
    command=stop_mouse,
    state="disabled"
)
stop_button.pack(pady=10)

# Close window
window.protocol("WM_DELETE_WINDOW", close_application)

# Run application
window.mainloop()
