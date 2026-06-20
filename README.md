# 🤖 Tech Support FAQ Chatbot

**CodeAlpha Artificial Intelligence Internship — Task 2**

A desktop chat-style application built with **Python (Tkinter)** that answers tech-support questions by matching user input against a curated FAQ knowledge base using **NLP preprocessing (NLTK)** and **TF-IDF + Cosine Similarity (scikit-learn)**.

---

## ✨ Features

- 💬 Real chat-bubble interface (like a messenger app) with timestamps
- 🧠 NLP pipeline: lowercasing, punctuation removal, stopword removal, and lemmatization (NLTK)
- 📊 TF-IDF vectorization + cosine similarity for matching user questions to the closest known FAQ
- 🎯 Confidence threshold — if no FAQ is a good enough match, the bot honestly says so instead of guessing
- 🖱️ Clickable "quick topic" suggestion chips to get started fast
- 📚 21 ready-made tech-support FAQ topics (passwords, billing, security, app crashes, devices, data export, payments, integrations, greetings, and more) — easy to extend in `faq_data.py`
- 🌙 Clean dark-themed UI

---

## 📁 Project Structure

```
CodeAlpha_FAQChatbot/
│
├── chatbot_gui.py       # Main application — run this file (the chat window)
├── chatbot_engine.py    # NLP + matching logic (preprocessing, TF-IDF, cosine similarity)
├── faq_data.py          # The FAQ knowledge base (questions + answers) — edit this to customize
├── requirements.txt     # Python dependencies
└── README.md             # This file
```

---

## 🛠️ Setup Instructions (VS Code)

### 1. Open the project folder in VS Code
File → Open Folder → select `CodeAlpha_FAQChatbot`

### 2. Create a virtual environment (recommended)
```bash
python -m venv venv
```
Activate it:
- **Windows:** `venv\Scripts\activate`
- **Mac/Linux:** `source venv/bin/activate`

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

> **Note:** `tkinter` ships with standard Python on Windows/macOS. On Linux, if missing:
> ```bash
> sudo apt-get install python3-tk
> ```

### 4. Run the application
```bash
python chatbot_gui.py
```

**First run only:** the app will automatically download a few small NLTK language data packages (stopwords, wordnet, punkt). This requires an internet connection the first time you run it — after that, it works offline.

A chat window will open. Type a tech-support question (e.g. *"How do I reset my password?"*) and press **Enter** or click **Send**.

---

## 🧠 How It Works (NLP Pipeline)

1. **Knowledge Base** (`faq_data.py`): Each FAQ entry has several example phrasings of the same question, plus one canonical answer.
2. **Preprocessing** (`chatbot_engine.py → preprocess()`):
   - Lowercase the text
   - Strip punctuation and numbers
   - Remove English stopwords (e.g. "the", "is", "how") using NLTK
   - Lemmatize each word (e.g. "crashing" → "crash") using NLTK's WordNet lemmatizer
3. **Vectorization**: All cleaned FAQ questions are converted into TF-IDF vectors (including bigrams, so phrases like "reset password" are captured, not just individual words).
4. **Matching**: When the user sends a message, it goes through the same preprocessing + vectorization, then **cosine similarity** is computed against every FAQ question. The highest-scoring match wins.
5. **Confidence Check**: If the best similarity score is below `0.25`, the bot admits it doesn't know rather than returning an unrelated answer.

---

## ➕ Customizing the FAQs

Open `faq_data.py` and add a new dictionary to the `FAQS` list:

```python
{
    "questions": [
        "How do I change my email address?",
        "Update my account email",
    ],
    "answer": "Go to Account Settings > Profile > Email, enter your new email, and confirm via the verification link we send you.",
},
```

The more example phrasings you provide per entry, the better the bot gets at recognizing different ways users might ask the same thing.

---

## 🚀 Possible Future Enhancements

- Add spell-correction for typos before matching
- Log unanswered questions to improve the FAQ database over time
- Add multi-turn context (remembering previous messages)
- Connect to a real support ticket system for unresolved queries

---

## 👤 Author

Built as part of the **CodeAlpha Artificial Intelligence Internship** (Task 2: Chatbot for FAQs).
