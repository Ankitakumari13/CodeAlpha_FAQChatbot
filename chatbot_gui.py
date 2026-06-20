"""
CodeAlpha Internship - Artificial Intelligence Task 2
Chatbot for FAQs (Tech Support)

A desktop chat-style GUI built with Tkinter. Uses NLP preprocessing
(tokenization, stopword removal, lemmatization via NLTK) plus TF-IDF +
cosine similarity (via scikit-learn) to match a user's question against
a tech-support FAQ knowledge base and return the best answer.

Author: <Your Name>
"""

import tkinter as tk
from tkinter import ttk
from datetime import datetime

from chatbot_engine import FAQChatbot


class ChatBubble:
    """Helper for rendering a single chat message bubble inside the canvas-based
    scrollable chat area."""

    def __init__(self, parent, text, sender, palette):
        self.frame = tk.Frame(parent, bg=palette["bg"])

        is_user = sender == "user"
        bubble_bg = palette["user_bubble"] if is_user else palette["bot_bubble"]
        fg = palette["user_text"] if is_user else palette["bot_text"]
        anchor_side = "e" if is_user else "w"

        inner = tk.Frame(self.frame, bg=palette["bg"])
        inner.pack(fill="x")

        label_sender = "You" if is_user else "Tech Support Bot"
        sender_label = tk.Label(
            inner,
            text=label_sender,
            font=("Segoe UI", 8, "bold"),
            bg=palette["bg"],
            fg=palette["muted"],
        )

        bubble = tk.Label(
            inner,
            text=text,
            font=("Segoe UI", 10),
            bg=bubble_bg,
            fg=fg,
            wraplength=420,
            justify="left",
            padx=12,
            pady=8,
        )

        timestamp = tk.Label(
            inner,
            text=datetime.now().strftime("%H:%M"),
            font=("Segoe UI", 7),
            bg=palette["bg"],
            fg=palette["muted"],
        )

        if is_user:
            timestamp.pack(side="right", anchor="e", padx=(0, 4))
            bubble.pack(side="right", anchor="e", padx=(60, 4))
            sender_label.pack(side="right", anchor="e", padx=(0, 4))
        else:
            sender_label.pack(side="left", anchor="w", padx=(4, 0))
            bubble.pack(side="left", anchor="w", padx=(4, 60))
            timestamp.pack(side="left", anchor="w", padx=(4, 0))


class ChatbotApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Tech Support FAQ Chatbot  |  CodeAlpha Internship Project")
        self.root.geometry("760x640")
        self.root.minsize(560, 480)

        self.palette = {
            "bg": "#0f172a",
            "panel": "#1e293b",
            "user_bubble": "#38bdf8",
            "user_text": "#0f172a",
            "bot_bubble": "#1e293b",
            "bot_text": "#e2e8f0",
            "muted": "#94a3b8",
            "accent": "#38bdf8",
        }

        self.root.configure(bg=self.palette["bg"])

        self.bot = FAQChatbot()

        self._build_styles()
        self._build_layout()
        self._show_welcome_message()

    # ------------------------------------------------------------------
    def _build_styles(self):
        style = ttk.Style()
        style.theme_use("clam")
        style.configure(
            "TButton",
            font=("Segoe UI", 10, "bold"),
            padding=8,
            background=self.palette["accent"],
            foreground="#0f172a",
        )
        style.map("TButton", background=[("active", "#0ea5e9")])

    def _build_layout(self):
        pal = self.palette

        # ---------- Header ----------
        header = tk.Frame(self.root, bg=pal["bg"])
        header.pack(fill="x", padx=20, pady=(18, 8))

        tk.Label(
            header,
            text="🤖 Tech Support FAQ Chatbot",
            font=("Segoe UI", 18, "bold"),
            bg=pal["bg"],
            fg="#ffffff",
        ).pack(anchor="w")

        tk.Label(
            header,
            text="CodeAlpha Internship Project — Task 2: Chatbot for FAQs",
            font=("Segoe UI", 9),
            bg=pal["bg"],
            fg=pal["muted"],
        ).pack(anchor="w")

        # ---------- Suggested topics ----------
        topics_frame = tk.Frame(self.root, bg=pal["bg"])
        topics_frame.pack(fill="x", padx=20, pady=(4, 8))

        tk.Label(
            topics_frame,
            text="Try asking:",
            font=("Segoe UI", 8, "italic"),
            bg=pal["bg"],
            fg=pal["muted"],
        ).pack(anchor="w")

        chips_frame = tk.Frame(topics_frame, bg=pal["bg"])
        chips_frame.pack(fill="x", pady=(4, 0))

        sample_topics = self.bot.list_topics()[:4]
        for topic in sample_topics:
            chip = tk.Button(
                chips_frame,
                text=topic,
                font=("Segoe UI", 8),
                bg=pal["panel"],
                fg=pal["bot_text"],
                relief="flat",
                padx=8,
                pady=4,
                cursor="hand2",
                command=lambda t=topic: self._send_quick(t),
            )
            chip.pack(side="left", padx=(0, 6))

        # ---------- Scrollable chat area ----------
        chat_container = tk.Frame(self.root, bg=pal["panel"])
        chat_container.pack(fill="both", expand=True, padx=20, pady=8)

        self.canvas = tk.Canvas(chat_container, bg=pal["panel"], highlightthickness=0)
        scrollbar = ttk.Scrollbar(chat_container, orient="vertical", command=self.canvas.yview)
        self.scrollable_frame = tk.Frame(self.canvas, bg=pal["panel"])

        self.scrollable_frame.bind(
            "<Configure>",
            lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all")),
        )
        self.canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw", width=700)
        self.canvas.configure(yscrollcommand=scrollbar.set)

        self.canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # Mouse wheel scrolling support
        self.canvas.bind_all("<MouseWheel>", self._on_mousewheel)

        # ---------- Input row ----------
        input_frame = tk.Frame(self.root, bg=pal["bg"])
        input_frame.pack(fill="x", padx=20, pady=(8, 18))

        self.entry = tk.Entry(
            input_frame,
            font=("Segoe UI", 11),
            bg=pal["panel"],
            fg=pal["bot_text"],
            insertbackground=pal["bot_text"],
            relief="flat",
        )
        self.entry.pack(side="left", fill="x", expand=True, ipady=8, padx=(0, 8))
        self.entry.bind("<Return>", lambda event: self._send_message())
        self.entry.focus_set()

        send_btn = ttk.Button(input_frame, text="Send ➤", command=self._send_message)
        send_btn.pack(side="right")

    # ------------------------------------------------------------------
    def _on_mousewheel(self, event):
        self.canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

    def _show_welcome_message(self):
        self._add_bubble(
            "Hi there! 👋 I'm your tech support assistant. Ask me about password resets, "
            "billing, account security, app issues, and more.",
            sender="bot",
        )

    def _send_quick(self, text):
        self.entry.delete(0, "end")
        self.entry.insert(0, text)
        self._send_message()

    def _send_message(self):
        user_text = self.entry.get().strip()
        if not user_text:
            return

        self._add_bubble(user_text, sender="user")
        self.entry.delete(0, "end")

        answer, confidence, matched_question = self.bot.get_response(user_text)
        self._add_bubble(answer, sender="bot")

    def _add_bubble(self, text, sender):
        bubble = ChatBubble(self.scrollable_frame, text, sender, self.palette)
        bubble.frame.pack(fill="x", pady=4, padx=8)
        # Scroll to bottom after rendering
        self.root.update_idletasks()
        self.canvas.yview_moveto(1.0)


def main():
    root = tk.Tk()
    app = ChatbotApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
