"""
chatbot_engine.py

Core NLP logic for the Tech Support FAQ Chatbot.

Approach:
    1. Preprocess all FAQ questions (lowercase, remove punctuation, remove
       stopwords, lemmatize) using NLTK.
    2. Convert the cleaned questions into TF-IDF vectors.
    3. When the user asks something, preprocess + vectorize their query the
       same way, then compute cosine similarity against every known FAQ
       question.
    4. Return the answer linked to the best-matching question, along with a
       confidence score. If the best score is below a threshold, respond
       with a polite fallback message instead of a wrong answer.
"""

import re
import string

import nltk
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from faq_data import FAQS


def _ensure_nltk_data():
    """Download required NLTK resources on first run only."""
    resources = [
        ("corpora/stopwords", "stopwords"),
        ("corpora/wordnet", "wordnet"),
        ("tokenizers/punkt", "punkt"),
        ("tokenizers/punkt_tab", "punkt_tab"),
        ("corpora/omw-1.4", "omw-1.4"),
    ]
    for path, package in resources:
        try:
            nltk.data.find(path)
        except LookupError:
            nltk.download(package, quiet=True)


_ensure_nltk_data()

_lemmatizer = WordNetLemmatizer()
try:
    _STOPWORDS = set(stopwords.words("english"))
except LookupError:  # pragma: no cover - safety net if download failed
    _STOPWORDS = set()


def preprocess(text: str) -> str:
    """Clean and normalize text: lowercase, strip punctuation/numbers,
    remove stopwords, and lemmatize each remaining word.
    """
    text = text.lower()
    text = re.sub(r"[^a-z\s]", " ", text)  # remove punctuation & digits
    tokens = text.split()
    tokens = [
        _lemmatizer.lemmatize(word) for word in tokens if word not in _STOPWORDS and len(word) > 1
    ]
    return " ".join(tokens)


class FAQChatbot:
    """A simple retrieval-based chatbot that answers questions by matching
    them against a fixed knowledge base using TF-IDF + cosine similarity."""

    CONFIDENCE_THRESHOLD = 0.25  # below this, we admit we don't know the answer

    def __init__(self, faqs=None):
        self.faqs = faqs if faqs is not None else FAQS

        # Flatten: every individual question phrase maps to its FAQ entry index
        self._all_questions = []
        self._question_to_faq_index = []
        for faq_index, entry in enumerate(self.faqs):
            for question in entry["questions"]:
                self._all_questions.append(question)
                self._question_to_faq_index.append(faq_index)

        self._cleaned_questions = [preprocess(q) for q in self._all_questions]

        self.vectorizer = TfidfVectorizer(ngram_range=(1, 2))
        self._question_vectors = self.vectorizer.fit_transform(self._cleaned_questions)

    def get_response(self, user_query: str):
        """Returns a tuple: (answer_text, confidence_score, matched_question)."""
        if not user_query or not user_query.strip():
            return (
                "Please type a question and I'll do my best to help!",
                0.0,
                None,
            )

        cleaned_query = preprocess(user_query)
        if not cleaned_query:
            return self._fallback_response(), 0.0, None

        query_vector = self.vectorizer.transform([cleaned_query])
        similarities = cosine_similarity(query_vector, self._question_vectors).flatten()

        best_index = similarities.argmax()
        best_score = similarities[best_index]

        if best_score < self.CONFIDENCE_THRESHOLD:
            return self._fallback_response(), best_score, None

        faq_index = self._question_to_faq_index[best_index]
        matched_question = self._all_questions[best_index]
        answer = self.faqs[faq_index]["answer"]

        return answer, best_score, matched_question

    @staticmethod
    def _fallback_response():
        return (
            "I'm not totally sure how to answer that yet. Could you try rephrasing your "
            "question, or contact our human support team at support@example.com for "
            "further help?"
        )

    def list_topics(self):
        """Returns the primary (first) question of each FAQ entry, useful for
        showing the user example questions they can ask."""
        return [entry["questions"][0] for entry in self.faqs]


if __name__ == "__main__":
    # Quick manual test when running this file directly
    bot = FAQChatbot()
    test_queries = [
        "how can i get a new password",
        "what's the cost of premium",
        "my app crashed again",
        "tell me a joke",
    ]
    for q in test_queries:
        answer, score, matched = bot.get_response(q)
        print(f"\nUser: {q}")
        print(f"Matched FAQ: {matched}  (confidence: {score:.2f})")
        print(f"Bot: {answer}")
