# Tkinter comes with Python, so I used it to make a quick desktop app window.
import tkinter as tk

# This is just for adding the current date and time next to each key event.
from datetime import datetime

# Path makes saving the exported text file a little easier.
from pathlib import Path

# filedialog lets the user pick where to save the log file.
# messagebox is just for the little popup after saving.
from tkinter import filedialog, messagebox


# Keeping these as globals is not the fanciest way, but it keeps the script easy to follow.
event_count = 0
root = tk.Tk()
counter_text = tk.StringVar()


def update_counter():
    # Simple helper so I do not repeat this line everywhere.
    counter_text.set("Captured events: " + str(event_count))


def on_key_press(event):
    # This function runs every time a key is pressed in the typing box.
    global event_count

    event_count = event_count + 1
    update_counter()

    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    key_name = event.keysym

    # Some keys have a visible character and some do not, so I handle both cases.
    if event.char:
        key_char = repr(event.char)
    else:
        key_char = "None"

    line = "[" + now + "] key=" + key_name + " char=" + key_char + "\n"
    log_box.insert("end", line)
    log_box.see("end")


def clear_log():
    # Clears the text area and resets the little counter at the top.
    global event_count
    log_box.delete("1.0", "end")
    event_count = 0
    update_counter()


def export_log():
    # Lets the user save the current log into a normal text file.
    save_path = filedialog.asksaveasfilename(
        title="Export log",
        defaultextension=".txt",
        filetypes=[("Text files", "*.txt")],
        initialfile="keyboard-monitor-log.txt",
    )

    if not save_path:
        return

    text_to_save = log_box.get("1.0", "end")
    Path(save_path).write_text(text_to_save, encoding="utf-8")
    messagebox.showinfo("Export complete", "Saved log to:\n" + save_path)


# Basic window setup.
root.title("Keyboard Event Monitor")
root.geometry("760x480")

intro_text = (
    "Educational demo: this app only logs keys typed while this window is focused."
)
intro_label = tk.Label(root, text=intro_text, anchor="w", justify="left", wraplength=720)
intro_label.pack(fill="x", padx=12, pady=(12, 8))

update_counter()
counter_label = tk.Label(root, textvariable=counter_text, anchor="w")
counter_label.pack(fill="x", padx=12)

# This top text area is where the event log appears.
log_box = tk.Text(root, height=18, wrap="word")
log_box.pack(fill="both", expand=True, padx=12, pady=12)
log_box.insert(
    "end",
    "Focus this window and type in the text area below to see events appear.\n\n",
)

# This lower box is the only place where key presses are tracked in this demo.
input_box = tk.Text(root, height=5, wrap="word")
input_box.pack(fill="both", expand=False, padx=12, pady=(0, 12))
input_box.bind("<KeyPress>", on_key_press)
input_box.focus_set()

button_frame = tk.Frame(root)
button_frame.pack(fill="x", padx=12, pady=(0, 12))

clear_button = tk.Button(button_frame, text="Clear Log", command=clear_log)
clear_button.pack(side="left")

export_button = tk.Button(button_frame, text="Export Log", command=export_log)
export_button.pack(side="left", padx=(8, 0))


# Starts the window loop and keeps the app open.
root.mainloop()
