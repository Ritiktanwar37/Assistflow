import yaml
import mlflow
import mlflow.sklearn
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.preprocessing import OneHotEncoder
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import f1_score

# Load config
with open("configs/config.yaml", "r") as f:
    config = yaml.safe_load(f)

EXPERIMENT_NAME = config["experiment"]["priority_experiment"]
MODEL_NAME = config["model"]["priority_model_name"]

mlflow.set_experiment(EXPERIMENT_NAME)


def load_data():
    df = pd.read_csv("data/processed/cleaned_data.csv")
    return df


def train():
    df = load_data()

    X = df[["text", "queue"]].fillna("").astype(str)   # BOTH features
    y = df["priority"]

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=config["training"]["test_size"],
        random_state=config["training"]["random_state"],
        stratify=y
    )

    preprocessor = ColumnTransformer(
        transformers=[
            ("text", TfidfVectorizer(
                max_features=10000,
                ngram_range=(1, 2)
            ), "text"),
            ("queue", OneHotEncoder(handle_unknown="ignore"), ["queue"])
        ]
    )

    pipeline = Pipeline([
        ("preprocessing", preprocessor),
        ("clf", LogisticRegression(
            max_iter=2000,
            class_weight="balanced"
        ))
    ])

    with mlflow.start_run():

        pipeline.fit(X_train, y_train)

        y_pred = pipeline.predict(X_test)
        f1 = f1_score(y_test, y_pred, average="weighted")

        mlflow.log_metric("f1_weighted", f1)
        mlflow.log_param("model_type", "LogisticRegression")
        mlflow.log_param("ngram_range", "(1,2)")
        mlflow.log_param("max_features", 10000)

        mlflow.sklearn.log_model(pipeline, "priority_model")

        print("Priority Model F1:", f1)

        run_id = mlflow.active_run().info.run_id

    mlflow.register_model(
        f"runs:/{run_id}/priority_model",
        MODEL_NAME
    )


if __name__ == "__main__":
    train()