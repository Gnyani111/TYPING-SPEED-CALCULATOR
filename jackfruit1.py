import tkinter as tk
from tkinter import messagebox
import time
text = "The quick brown fox jumps over the lazy dog"
class TypingSpeedTest:
    def __init__(self, root):
        self.root = root
        self.root.title("Typing Speed Test")
        self.start_time = None
        tk.Label(root, text="Type the following sentence:", font=("Arial", 14)).pack(pady=10)
        tk.Label(root, text=text, font=("Arial", 12), wraplength=500, fg="blue").pack(pady=5)
        self.typing_box = tk.Text(root, height=5, width=60, font=("Arial", 12))
        self.typing_box.pack(pady=10)
        self.start_button = tk.Button(root, text="Start Test", font=("Arial", 12), command=self.start_test)
        self.start_button.pack(pady=5)
        self.finish_button = tk.Button(root, text="Finish", font=("Arial", 12), command=self.finish_test, state="disabled")
        self.finish_button.pack(pady=5)
        self.result_label = tk.Label(root, text="", font=("Arial", 12))
        self.result_label.pack(pady=10)

    def start_test(self):
        self.typing_box.delete("1.0", tk.END)
        self.result_label.config(text="")
        self.start_time = time.time()
        self.finish_button.config(state="normal")
        self.start_button.config(state="disabled")

    def finish_test(self):
        end_time = time.time()
        time_taken = end_time - self.start_time
        typed_text = self.typing_box.get("1.0", tk.END).strip()
        word_count = len(typed_text.split())
        wpm = word_count / (time_taken / 60)
        cpm = len(typed_text) / (time_taken / 60)
        correct_chars = 0
        for i in range(min(len(typed_text), len(text))):
            if typed_text[i] == text[i]:
                correct_chars += 1
        accuracy = (correct_chars / len(text)) * 100
        result = (
            f"Time Taken: {time_taken:.2f} seconds\n"
            f"Words Per Minute (WPM): {wpm:.2f}\n"
            f"Characters Per Minute (CPM): {cpm:.2f}\n"
            f"Accuracy: {accuracy:.2f}%"
        )
        self.result_label.config(text=result)
        self.start_button.config(state="normal")
        self.finish_button.config(state="disabled")
root = tk.Tk()
app = TypingSpeedTest(root)
root.mainloop()
