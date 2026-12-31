"""Intent recognition and response generation."""
import random
from dataclasses import dataclass

import joblib

from chatbot.model import MODEL_PATH, build_pipeline, load_intents, training_data
from chatbot.preprocess import preprocess

FALLBACK = ("Sorry, I didn't understand that. I can help with courses, fees, admission, "
            "schedule, certificates, placement and refunds.")
THRESHOLD = 0.20


@dataclass
class Reply:
    text: str
    intent: str
    confidence: float


class Chatbot:
    def __init__(self, threshold: float = THRESHOLD):
        intents = load_intents()
        self.responses = {i["tag"]: i["responses"] for i in intents}
        self.threshold = threshold
        if MODEL_PATH.exists():
            self.model = joblib.load(MODEL_PATH)
        else:
            self.model = build_pipeline().fit(*training_data(intents))
        self.vocabulary = {w for i in intents for p in i["patterns"] for w in preprocess(p)}

    def predict(self, text: str) -> tuple[str, float]:
        tokens = preprocess(text)
        if not tokens or not self.vocabulary.intersection(tokens):
            return "fallback", 0.0
        probs = self.model.predict_proba([text])[0]
        best = probs.argmax()
        tag, score = str(self.model.classes_[best]), float(probs[best])
        if tag == "out_of_scope" or score < self.threshold:
            tag = "fallback"
        return tag, score

    def reply(self, text: str) -> Reply:
        tag, score = self.predict(text)
        answer = random.choice(self.responses[tag]) if tag in self.responses else FALLBACK
        return Reply(answer, tag, score)
