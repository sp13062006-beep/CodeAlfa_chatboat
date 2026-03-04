import tkinter as tk
from tkinter import scrolledtext

# ---------------- Chatbot Logic ----------------
def simple_chatbot(user):
    user_inp = user.lower()

    greetings = ['hi', 'hello', 'hey', 'hola']
    questions_patterns = ['how are you', 'how was your day']
    name_patterns = ['what is your name']
    goodbye_patterns = ['bye', 'adios']
    thanks_patterns = ['thank you', 'thanks', 'thx']

    if any(greeting in user_inp for greeting in greetings):
        return "Hello! How may I help you? 😊"

    elif any(pattern in user_inp for pattern in questions_patterns):
        return "I'm doing good. My day was great! Thanks for asking 😊"

    elif any(pattern in user_inp for pattern in name_patterns):
        return "My name is Maya 🤖 I'm an AI based Chatbot."

    elif any(pattern in user_inp for pattern in goodbye_patterns):
        return "Goodbye! Have a great day 👋"

    elif any(pattern in user_inp for pattern in thanks_patterns):
        return "You're welcome! 😊"

    else:
        return "Sorry 😔 I didn't understand that. Please try again."

# ---------------- Send Message ----------------
def send_message():
    user_text = user_entry.get()
    if user_text.strip() == "":
        return

    chat_area.config(state=tk.NORMAL)
    chat_area.insert(tk.END, "You: " + user_text + "\n", "user")
    response = simple_chatbot(user_text)
    chat_area.insert(tk.END, "Bot: " + response + "\n\n", "bot")
    chat_area.config(state=tk.DISABLED)

    user_entry.delete(0, tk.END)
    chat_area.yview(tk.END)

# ---------------- GUI Window ----------------
window = tk.Tk()
window.title("🌟 AI Chatbot")
window.geometry("500x550")
window.configure(bg="#1e1e2f")  # Dark background

# ---------------- Title ----------------
title = tk.Label(
    window,
    text="AI Chatbot 🤖",
    font=("Segoe UI", 18, "bold"),
    fg="#ffffff",
    bg="#1e1e2f"
)
title.pack(pady=10)

# ---------------- Chat Area ----------------
chat_area = scrolledtext.ScrolledText(
    window,
    wrap=tk.WORD,
    font=("Segoe UI", 11),
    bg="#2b2b3c",
    fg="#ffffff",
    state=tk.DISABLED
)
chat_area.pack(padx=15, pady=10, fill=tk.BOTH, expand=True)

# Chat colors
chat_area.tag_config("user", foreground="#00d4ff")
chat_area.tag_config("bot", foreground="#90ee90")

# ---------------- Input Frame ----------------
input_frame = tk.Frame(window, bg="#1e1e2f")
input_frame.pack(padx=15, pady=10, fill=tk.X)

user_entry = tk.Entry(
    input_frame,
    font=("Segoe UI", 12),
    bg="#ffffff",
    fg="#000000"
)
user_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 10))

send_btn = tk.Button(
    input_frame,
    text="Send ➤",
    font=("Segoe UI", 11, "bold"),
    bg="#00d4ff",
    fg="#000000",
    command=send_message
)
send_btn.pack(side=tk.RIGHT)

# ---------------- Welcome Message ----------------
chat_area.config(state=tk.NORMAL)
chat_area.insert(tk.END, "Bot: Hola! I'm Maya 🤖 How can I help you?\n\n", "bot")
chat_area.config(state=tk.DISABLED)

# ---------------- Run App ----------------
window.mainloop()
