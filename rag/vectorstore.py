from sentence_transformers import SentenceTransformer
from typing import List,Any
import numpy as np
import os
import uuid
import chromadb


class VectorStore:
    def __init__(self,collection_name:str="my_Collection",persistent_dir:str="./vector_db"):
        self.collection_name = collection_name
        self.persistent_dir = persistent_dir
        self.client = None
        self.collection = None
        self._initialize_client()

    def _initialize_client(self):
        try:
            os.makedirs(self.persistent_dir, exist_ok=True)

            self.client = chromadb.PersistentClient(
                path=self.persistent_dir
            )

            self.collection = self.client.get_or_create_collection(
                name=self.collection_name,
                metadata={"description": "PDF documents for RAG"}
            )

            print(f"Vector store initialized with collection: {self.collection_name}")

        except Exception as e:
            raise Exception(f"Error initializing vector store: {e}")  

    def _sanitize_for_storage(self, text: str) -> str:
        if not isinstance(text, str):
            return ""

        # Remove problematic unicode
        text = text.encode("utf-8", errors="ignore").decode("utf-8", errors="ignore")
        return text          

    def add_documents(self, documents: List[Any], embeddings: np.ndarray):
        if len(documents) != len(embeddings):
            raise ValueError("Number of documents must match number of embeddings")

        print(f"Adding {len(documents)} documents to vector store")

        ids = []
        metadatas = []
        texts = []
        embedding_list = []

        for i, (doc, embedding) in enumerate(zip(documents, embeddings)):
            doc_id = f"doc_{uuid.uuid4().hex[:8]}_{i}"

            ids.append(doc_id)

            # 🔥 IMPORTANT CHANGE: Include queue in metadata
            metadatas.append({
                "source": doc.metadata.get("source", "pdf"),
                "page": doc.metadata.get("page", i),
                "doc_id": doc_id,
                "queue": doc.metadata.get("queue", None)  # <-- NEW
            })

            clean_text = self._sanitize_for_storage(doc.page_content)
            texts.append(clean_text)
            embedding_list.append(embedding.tolist())

        try:
            self.collection.add(
                ids=ids,
                documents=texts,
                metadatas=metadatas,
                embeddings=embedding_list
            )
            print(f"Successfully added {len(ids)} documents")

        except Exception as e:
            raise Exception(f"Error adding documents: {e}")