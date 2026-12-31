# AI Chatbot using NLP (cognevance_chatbot)

A helpdesk chatbot for **LearnHub**, a fictional training institute. It recognises the intent of a question and replies; if it is unsure, it says so. All courses, fees and policies are sample data.

![Chat demo](screenshots/02_chat.png)

## Technologies
Python 3.11+, NLTK (tokenizing, stemming), scikit-learn (TF-IDF + Logistic Regression), Streamlit, pytest.

## Workflow
1. `data/build_dataset.py` creates `intents.json` (hand-written training data) and the test queries.
2. `chatbot/preprocess.py` lowercases, tokenizes, removes punctuation and filler words, stems.
3. `train.py` trains on word and character TF-IDF features and saves the model.
4. `chatbot/engine.py` predicts the intent; low confidence or out-of-scope gives a fallback reply.
5. `app.py` is the chat interface.

## Run
```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python train.py
streamlit run app.py
```
Tests: `python -m pytest` | Evaluation: `python evaluate.py`

## Structure
```
app.py  train.py  evaluate.py  requirements.txt
chatbot/   preprocess.py, model.py, engine.py
data/      build_dataset.py, intents.json, test_queries.csv, final_queries.csv
models/    intent_model.joblib
reports/   documentation.md, evaluation.md, confusion_matrix.png
tests/     test_chatbot.py
screenshots/
```

## Results
| Test | Score |
|---|---|
| 6-fold cross-validation | 54.4% |
| Final queries, in scope | 14/17 |
| Final queries, out of scope rejected | 5/7 |

See [reports/evaluation.md](reports/evaluation.md) for the mistakes.
