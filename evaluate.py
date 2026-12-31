"""Cross-validation on training patterns + a separate test on unseen queries."""
import csv

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.metrics import ConfusionMatrixDisplay, accuracy_score, classification_report
from sklearn.model_selection import StratifiedKFold, cross_val_predict

from chatbot.engine import Chatbot
from chatbot.model import ROOT, build_pipeline, load_intents, training_data

if __name__ == "__main__":
    texts, labels = training_data(load_intents())
    cv = StratifiedKFold(n_splits=6, shuffle=True, random_state=42)
    cv_pred = cross_val_predict(build_pipeline(), texts, labels, cv=cv)

    bot = Chatbot()

    def score(filename: str) -> list[str]:
        with open(ROOT / "data" / filename, encoding="utf-8") as f:
            rows = list(csv.DictReader(f))
        pred = [bot.predict(r["query"])[0] for r in rows]
        known = [(r["expected"], p) for r, p in zip(rows, pred) if r["expected"] != "fallback"]
        unknown = [p for r, p in zip(rows, pred) if r["expected"] == "fallback"]
        wrong = [f'- "{r["query"]}": expected {r["expected"]}, got {p}'
                 for r, p in zip(rows, pred) if p != r["expected"]]
        return [f"- In-scope correct: **{sum(e == p for e, p in known)}/{len(known)}**",
                f"- Out-of-scope rejected: **{sum(p == 'fallback' for p in unknown)}/{len(unknown)}**",
                "", "Mistakes:", "", *(wrong or ["None"])]

    report = "\n".join([
        "# Evaluation", "",
        f"- 6-fold cross-validation accuracy: **{accuracy_score(labels, cv_pred):.1%}** ({len(texts)} patterns)",
        "", "## Development queries (used while tuning)", "", *score("test_queries.csv"),
        "", "## Final queries (scored after tuning)", "", *score("final_queries.csv"),
        "", "## Cross-validation report", "", "```",
        classification_report(labels, cv_pred), "```", "",
    ])
    (ROOT / "reports" / "evaluation.md").write_text(report, encoding="utf-8")
    fig, ax = plt.subplots(figsize=(10, 9))
    ConfusionMatrixDisplay.from_predictions(labels, cv_pred, ax=ax, xticks_rotation=90,
                                            colorbar=False, cmap="Blues")
    ax.set_title("Cross-validation confusion matrix")
    fig.tight_layout()
    fig.savefig(ROOT / "reports" / "confusion_matrix.png", dpi=130)
    print(report.split("## Cross-validation report")[0])
