import yaml
import mlflow
import mlflow.sklearn
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import f1_score
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.pipeline import Pipeline


# -----------------------------
# Load Configuration
# -----------------------------
with open("configs/config.yaml", "r") as f:
    config = yaml.safe_load(f)

EXPERIMENT_NAME = config["experiment"]["queue_experiment"]
MODEL_NAME = config["model"]["queue_model_name"]

mlflow.set_experiment(EXPERIMENT_NAME)


# -----------------------------
# Load Data
# -----------------------------
def load_data():
    df = pd.read_csv("data/processed/cleaned_data.csv")
    return df


# -----------------------------
# Training Function
# -----------------------------
def train():

    df = load_data()

    # Ensure clean text
    X = df["text"].fillna("").astype(str)
    y = df["queue"]

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=config["training"]["test_size"],
        random_state=config["training"]["random_state"],
        stratify=y
    )

    # -----------------------------
    # Create Full Pipeline
    # -----------------------------
    pipeline = Pipeline([
        (
            "tfidf",
            TfidfVectorizer(
                max_features=8000,
                ngram_range=(1, 2),
                min_df=3,
                max_df=0.9
            )
        ),
        (
            "classifier",
            LogisticRegression(
                max_iter=2000,
                class_weight="balanced"
            )
        )
    ])

    # -----------------------------
    # MLflow Tracking
    # -----------------------------
    with mlflow.start_run():

        # Train
        pipeline.fit(X_train, y_train)

        # Predict
        y_pred = pipeline.predict(X_test)

        # Evaluate
        f1 = f1_score(y_test, y_pred, average="weighted")

        print("F1 Weighted:", f1)

        # Log metrics
        mlflow.log_metric("f1_weighted", f1)

        # Log parameters
        mlflow.log_param("vectorizer", "tfidf")
        mlflow.log_param("model_type", "LogisticRegression")
        mlflow.log_param("max_features", 8000)
        mlflow.log_param("ngram_range", "(1,2)")

        # Log full pipeline
        mlflow.sklearn.log_model(
            pipeline,
            artifact_path="queue_model",
            registered_model_name=MODEL_NAME
        )


# -----------------------------
# Run Script
# -----------------------------
if __name__ == "__main__":
    train()