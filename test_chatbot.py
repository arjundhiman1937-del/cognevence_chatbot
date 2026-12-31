import pytest

from chatbot.engine import Chatbot
from chatbot.preprocess import preprocess


@pytest.fixture(scope="module")
def bot():
    return Chatbot()


def test_preprocess_stems_and_drops_punctuation():
    assert preprocess("The Courses, please!") == ["cours"]


@pytest.mark.parametrize("text,intent", [
    ("hello", "greeting"), ("what is the fee", "fees"),
    ("can i get a refund", "refund"), ("do you give a certificate", "certificate"),
])
def test_known_intents(bot, text, intent):
    assert bot.reply(text).intent == intent


@pytest.mark.parametrize("text", ["", "???", "asdfgh qwerty"])
def test_unknown_input_falls_back(bot, text):
    assert bot.reply(text).intent == "fallback"
