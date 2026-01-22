import tkinter as tk
import random
import time

sentences = [
    "The quick brown fox jumps over the lazy dog.",
    "Python is a powerful and easy to learn programming language.",
    "Typing tests can help improve your speed and accuracy.",
    "Practice makes perfect when learning to code.",
    "When the going gets tough, the tough get going.",
    "'I'll be back!', he says, and rams the car right into the police station!"
]

class TypingTestApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Typing Speed Test")

        # create two frames
        self.welcome_frame = tk.Frame(root, bg="lightblue")
        self.typing_frame = tk.Frame(root)

        self.setup_welcome_screen()
        self.setup_typing_screen()

        # Show welcome first
        self.show_welcome()

    def setup_welcome_screen(self):
        label = tk.Label(self.welcome_frame, text="Welcome to the Typing Speed Test!", font=("Arial", 20, "bold"), bg="lightblue", fg="#112A46")
        label.grid(row=0, column=0, columnspan=2, sticky="we", padx=(25, 0), pady=(170, 20))

        btn_start = tk.Button(self.welcome_frame, text="Start Typing", width=10, font=("Arial", 14), command=self.show_typing, bg="green", fg="white")
        btn_start.grid(row=1, column=0, pady=10, padx=20, sticky="e")

        btn_exit = tk.Button(self.welcome_frame, text="Exit", width=10, font=("Arial", 14), command=self.root.destroy, bg="#FF383C", fg="white")
        btn_exit.grid(row=1, column=1, pady=10, padx=20, sticky="w")

    def setup_typing_screen(self):
        # clear frame before adding widgets
        for widget in self.typing_frame.winfo_children():
            widget.destroy()

        self.start_time = None
        self.sentence = random.choice(sentences)

        # Sentence label
        self.heading = tk.Label(self.typing_frame, text="Type the Following in the Text Box:", font=("Arial", 16, "bold"))
        self.heading.grid(row=0, column=0, columnspan=2, pady=10, sticky="we")

        self.sentence_label = tk.Label(self.typing_frame, text=self.sentence, wraplength=500, font=("Courier", 12), fg="blue")
        self.sentence_label.grid(row=1, column=0, columnspan=2, pady=5)

        self.textbox = tk.Text(self.typing_frame, width=56, height=4, font=("Courier", 12))
        self.textbox.grid(row=2, column=0, columnspan=2, padx=(10, 10), pady=5, sticky="ew")
        self.textbox.bind("<KeyRelease>", self.on_keypress)

        self.feedback_label = tk.Label(self.typing_frame, text="",  font=("Arial", 12), justify="left")
        self.feedback_label.grid(row=3, column=0, padx=(20, 10), pady=5, sticky="w")
        
        self.submit_button = tk.Button(self.typing_frame, text="Submit", command=self.show_result, font=("Arial", 12), bg="green", fg="white")
        self.submit_button.grid(row=3, column=1, padx=10, pady=10, sticky="e")

        self.result_title = tk.Label(self.typing_frame, text="", font=("Arial", 14, "bold"))
        self.result_title.grid(row=4, column=0, columnspan=2)

        self.result_text = tk.Label(self.typing_frame, text="", width=17, height=5, font=("Arial", 12, "bold"), justify="left", fg="white")
        self.result_text.grid(row=5, column=0, columnspan=2, pady=(10, 20))

        self.button_frame = tk.Frame(self.typing_frame)
        self.button_frame.grid(row=6, column=0, columnspan=2, pady=10)

        self.restart_button = tk.Button(self.button_frame, text="Restart", command=self.restart, font=("Arial", 12), bg="#137CD8", fg="white", width=6)
        self.restart_button.grid(row=0, column=0, padx=(0, 50), sticky="e")

        self.quit_button = tk.Button(self.button_frame, text="Quit", command=self.show_welcome, font=("Arial", 12), bg="#FF383C", fg="white", width=6)
        self.quit_button.grid(row=0, column=1, sticky="w")

        self.start_time = time.time()
        self.textbox.focus()

    def show_welcome(self):
        self.typing_frame.pack_forget()
        self.welcome_frame.pack(fill='both', expand=True)

    def show_typing(self):
        self.welcome_frame.pack_forget()
        self.typing_frame.pack(fill='both', expand=True)
        self.restart()

    def restart(self):
        self.sentence = random.choice(sentences)
        self.sentence_label.config(text=self.sentence)
        self.textbox.config(state="normal")
        self.textbox.delete("1.0", tk.END)
        self.textbox.config(fg="black")
        self.feedback_label.config(text="")
        self.result_title.config(text="")
        self.result_text.config(text="", bg=root.cget("bg"))
        self.start_time = time.time()
        self.textbox.focus()

    def on_keypress(self, event=None):
        typed_text = self.textbox.get("1.0", "end-1c")
        correct_text = self.sentence[:len(typed_text)]

        if "  " in typed_text:
            self.textbox.config(fg="purple")
            self.feedback_label.config(text="⚠ Extra blank spaces detected!", fg="purple")
            return

        if typed_text == correct_text:
            self.textbox.config(fg="green")
            self.feedback_label.config(text="✓ Correct so far!", fg="green")
        else:
            self.textbox.config(fg="red")
            self.feedback_label.config(text="✗ Mistake detected!", fg="red")

        if typed_text == self.sentence:
            self.show_result()

    def show_result(self):
        typed_text = self.textbox.get("1.0", "end-1c")
        text_length = len(typed_text)
        end_time = time.time()
        time_taken = end_time - self.start_time

        word_count = len(typed_text.split())
        wpm = (word_count / time_taken) * 60 if time_taken > 0 else 0

        mistakes = sum(1 for a, b in zip(typed_text, self.sentence) if a != b)
        mistakes += abs(len(typed_text) - len(self.sentence))

        total_chars = max(len(self.sentence), text_length)
        correct_chars = total_chars - mistakes
        accuracy = (correct_chars / total_chars) * 100 if total_chars > 0 else 0

        result = (
            f"Time       : {time_taken:.2f}s\n"
            f"WPM       : {wpm:.2f}\n"
            f"Mistakes : {mistakes}\n"
            f"Accuracy : {accuracy:.2f}%"
        )

        self.result_title.config(text="RESULTS")

        if typed_text == self.sentence:
            self.result_text.config(text=result, bg="#3EB06C")
        else:
            self.result_text.config(text=result, bg="#FA6C6F")

        self.textbox.config(state="disabled")
        self.feedback_label.config(text="")

if __name__ == "__main__":
    root = tk.Tk()
    app = TypingTestApp(root)
    root.mainloop()
