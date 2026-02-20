import mlflow.sklearn
import yaml

with open("configs/config.yaml", "r") as f:
    config = yaml.safe_load(f)

QUEUE_MODEL_NAME = config["model"]["queue_model_name"]
PRIORITY_MODEL_NAME = config["model"]["priority_model_name"]


def load_queue_model(stage="latest"):
    model_uri = f"models:/{QUEUE_MODEL_NAME}/{stage}"
    model = mlflow.sklearn.load_model(model_uri)
    return model, "latest"  # simplify version return for now


def load_priority_model(stage="latest"):
    model_uri = f"models:/{PRIORITY_MODEL_NAME}/{stage}"
    model = mlflow.sklearn.load_model(model_uri)
    return model, "latest"