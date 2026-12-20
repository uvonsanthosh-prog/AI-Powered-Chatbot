import json
import re
from pathlib import Path
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

class FAQChatbot:
    """A lightweight FAQ chatbot using TF-IDF and cosine similarity."""

    def __init__(self, intents_path, threshold=0.16):
        self.threshold = threshold
        path = Path(intents_path)
        with path.open("r", encoding="utf-8") as file:
            self.intents = json.load(file)["intents"]

        self.questions = []
        self.responses = []
        self.labels = []
        for intent in self.intents:
            for question in intent["questions"]:
                self.questions.append(question)
                self.responses.append(intent["answer"])
                self.labels.append(intent["tag"])

        self.vectorizer = TfidfVectorizer(
            lowercase=True,
            ngram_range=(1, 2),
            token_pattern=r"(?u)\b\w+\b"
        )
        self.question_vectors = self.vectorizer.fit_transform(self.questions)

    def get_response(self, message):
        cleaned = re.sub(r"\s+", " ", message).strip()
        vector = self.vectorizer.transform([cleaned])
        scores = cosine_similarity(vector, self.question_vectors)[0]
        best_index = int(scores.argmax())
        confidence = float(scores[best_index])

        if confidence < self.threshold or not cleaned:
            return {
                "response": "I'm not sure I understood that. Could you rephrase your question? You can ask about courses, fees, timings, contact details or refunds.",
                "intent": "fallback",
                "confidence": round(confidence, 3)
            }

        return {
            "response": self.responses[best_index],
            "intent": self.labels[best_index],
            "confidence": round(confidence, 3)
        }
