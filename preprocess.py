"""NLP preprocessing: lowercase -> tokenize -> drop punctuation -> stem (no NLTK downloads needed)."""
import re

from nltk.stem import PorterStemmer
from nltk.tokenize import wordpunct_tokenize

_stemmer = PorterStemmer()
# Only filler words. Question words (how, what, when) carry intent, so they are kept.
FILLERS = {"a", "an", "the", "please", "pls", "bro"}


def preprocess(text: str) -> list[str]:
    tokens = wordpunct_tokenize(text.lower())
    return [_stemmer.stem(t) for t in tokens if re.fullmatch(r"[a-z0-9]+", t) and t not in FILLERS]
