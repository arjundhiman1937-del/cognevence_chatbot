"""Train the intent model and save it to models/."""
import joblib

from chatbot.model import MODEL_PATH, build_pipeline, load_intents, training_data

if __name__ == "__main__":
    texts, labels = training_data(load_intents())
    model = build_pipeline().fit(texts, labels)
    MODEL_PATH.parent.mkdir(exist_ok=True)
    joblib.dump(model, MODEL_PATH)
    print(f"Trained on {len(texts)} patterns, {len(set(labels))} intents -> {MODEL_PATH.name}")
