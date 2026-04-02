import tkinter as tk
from datetime import datetime
from pathlib import Path
from tkinter import filedialog, messagebox


class KeyboardMonitorApp:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Keyboard Event Monitor")
        self.root.geometry("760x480")

        self.event_count = 0

        intro = (
            "Educational demo: this app only logs keys typed while this window is focused."
        )
        tk.Label(root, text=intro, anchor="w", justify="left", wraplength=720).pack(
            fill="x", padx=12, pady=(12, 8)
        )

        self.counter_var = tk.StringVar(value="Captured events: 0")
        tk.Label(root, textvariable=self.counter_var, anchor="w").pack(
            fill="x", padx=12
        )

        self.log = tk.Text(root, height=18, wrap="word")
        self.log.pack(fill="both", expand=True, padx=12, pady=12)
        self.log.insert(
            "end",
            "Focus this window and type in the text area below to see events appear.\n\n",
        )

        self.input_box = tk.Text(root, height=5, wrap="word")
        self.input_box.pack(fill="both", expand=False, padx=12, pady=(0, 12))
        self.input_box.bind("<KeyPress>", self.on_key_press)
        self.input_box.focus_set()

        button_frame = tk.Frame(root)
        button_frame.pack(fill="x", padx=12, pady=(0, 12))

        tk.Button(button_frame, text="Clear Log", command=self.clear_log).pack(
            side="left"
        )
        tk.Button(button_frame, text="Export Log", command=self.export_log).pack(
            side="left", padx=(8, 0)
        )

    def on_key_press(self, event: tk.Event) -> None:
        self.event_count += 1
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        key_name = event.keysym
        char_display = repr(event.char) if event.char else "None"
        message = f"[{timestamp}] key={key_name} char={char_display}\n"
        self.log.insert("end", message)
        self.log.see("end")
        self.counter_var.set(f"Captured events: {self.event_count}")

    def clear_log(self) -> None:
        self.log.delete("1.0", "end")
        self.event_count = 0
        self.counter_var.set("Captured events: 0")

    def export_log(self) -> None:
        destination = filedialog.asksaveasfilename(
            title="Export log",
            defaultextension=".txt",
            filetypes=[("Text files", "*.txt")],
            initialfile="keyboard-monitor-log.txt",
        )
        if not destination:
            return

        Path(destination).write_text(self.log.get("1.0", "end"), encoding="utf-8")
        messagebox.showinfo("Export complete", f"Saved log to:\n{destination}")


if __name__ == "__main__":
    root = tk.Tk()
    KeyboardMonitorApp(root)
    root.mainloop()
