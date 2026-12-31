# Project Documentation: AI Chatbot using NLP

## Objective
Answer common student questions (courses, fees, admission, schedule, refunds and so on) automatically.

## Dataset
Hand-written for this project: 18 intents, 226 example phrases, including an `out_of_scope` class. The institute and its details are fictional.

## Preprocessing
Lowercase, tokenize (`wordpunct_tokenize`), remove punctuation and filler words, apply the Porter stemmer. Question words are kept because they change the meaning.

## Model
Word 1-2 gram TF-IDF plus character 3-5 gram TF-IDF (helps with typos), then Logistic Regression.
A small dataset suits a linear model; a deep network would overfit it.

## Response generation
Retrieval based: a reply is picked from the list for the predicted intent. The bot falls back when the input shares no words with the training data, is classed as out of scope, or scores below 0.20 confidence.

## Testing and improvement
The first version rejected only 2 of 6 out-of-scope queries, so an `out_of_scope` class was added (5 of 6 on the same queries). Because those queries influenced the change, a new set was written and scored afterwards: 14/17 in scope, 5/7 out of scope.

## Limitations
- Small dataset, so cross-validation accuracy is low (54.4%): with about 12 phrases per intent, each held-out phrase often uses words the model has not seen.
- Test queries were written by the same author as the training data, so real users would likely score lower.
- One intent per message, no conversation memory, English only.
- It cannot tell courses apart: a fee question lists all fees.

## Future work
Collect real user questions, add entity extraction for course names, try sentence embeddings.
