import numpy as np
from sklearn.metrics.pairwise import cosine_similarity


class SemanticCache:

    def __init__(self, similarity_threshold=0.92):
        self.similarity_threshold = similarity_threshold
        self.cache = []  # store dicts: {"embedding": ..., "response": ...}

    def check_cache(self, query_embedding):

        if not self.cache:
            return None

        embeddings = np.array([item["embedding"] for item in self.cache])

        similarities = cosine_similarity(query_embedding, embeddings)[0]

        best_index = np.argmax(similarities)
        best_score = similarities[best_index]

        if best_score >= self.similarity_threshold:
            return self.cache[best_index]["response"]

        return None

    def add_to_cache(self, embedding, response):
        self.cache.append({
            "embedding": embedding[0],
            "response": response
        })