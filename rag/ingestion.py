import pandas as pd
from rag.embedder import Embedder
from rag.vector_store import VectorStore


def ingest_resolved_tickets(csv_path="data/processed/cleaned_data.csv"):

    df = pd.read_csv(csv_path)

    # Only use resolved tickets for knowledge base
    # If you have a status column, filter:
    # df = df[df["status"] == "RESOLVED"]

    embedder = Embedder()
    vector_store = VectorStore()

    documents = []
    embeddings = []

    for idx, row in df.iterrows():

        text = row["text"]
        queue = row["queue"]

        embedding = embedder.generate_embedding([text])[0]

        # 🔥 This is where queue metadata is attached
        doc = type("Doc", (), {})()  # simple dynamic object
        doc.page_content = text
        doc.metadata = {
            "queue": queue,      # VERY IMPORTANT
            "source": "historical_ticket"
        }

        documents.append(doc)
        embeddings.append(embedding)

    vector_store.add_documents(documents, embeddings)

    print("Ingestion complete.")


if __name__ == "__main__":
    ingest_resolved_tickets()