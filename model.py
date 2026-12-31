"""Builds the intent classification pipeline."""
import json
from pathlib import Path

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import FeatureUnion, Pipeline

from chatbot.preprocess import preprocess

ROOT = Path(__file__).resolve().parent.parent
INTENTS_PATH = ROOT / "data" / "intents.json"
MODEL_PATH = ROOT / "models" / "intent_model.joblib"


def load_intents(path: Path = INTENTS_PATH) -> list[dict]:
    return json.loads(path.read_text(encoding="utf-8"))["intents"]


def training_data(intents: list[dict]) -> tuple[list[str], list[str]]:
    pairs = [(p, i["tag"]) for i in intents for p in i["patterns"]]
    texts, labels = zip(*pairs)
    return list(texts), list(labels)


def build_pipeline() -> Pipeline:
    features = FeatureUnion([
        # word features capture meaning, character features tolerate typos
        ("words", TfidfVectorizer(tokenizer=preprocess, token_pattern=None, ngram_range=(1, 2))),
        ("chars", TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 5))),
    ])
    return Pipeline([("features", features),
                     ("clf", LogisticRegression(C=20, max_iter=2000))])
