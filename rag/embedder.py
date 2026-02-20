from sentence_transformers import SentenceTransformer
from typing import List,Any
import numpy as np

class Embedder:
    def __init__(self, model_name: str = "all-MiniLM-L6-v2"):
        self.model_name = model_name
        self.model = None
        self._load_model()

    def _load_model(self):
        try:
            self.model = SentenceTransformer(self.model_name)
        except Exception as e:
            raise RuntimeError(f"Error loading model: {e}")

    def sanitize_text(self, text: str) -> str | None:
        if not isinstance(text, str):
            return None

        text = text.encode("utf-8", errors="ignore").decode("utf-8", errors="ignore")
        text = text.strip()

        if not text:
            return None

        return text

    def generate_embedding(self, texts: List[str]) -> np.ndarray:
        if self.model is None:
            raise ValueError("Model not loaded")

        cleaned_texts = []
        for t in texts:
            sanitized = self.sanitize_text(t)
            if sanitized:
                cleaned_texts.append(sanitized)

        if not cleaned_texts:
            return np.array([])

        embeddings = self.model.encode(
            cleaned_texts,
            convert_to_numpy=True,
            normalize_embeddings=True
        )

        return embeddings