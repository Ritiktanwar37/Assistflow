from typing import List, Dict, Any
from .vectorstore import VectorStore
from .embedder import Embedder

class RAGRetriever:
    def __init__(self,vectorstore:VectorStore,embedding_manager:Embedder):
        self.vectorstore = vectorstore
        self.embedding_manager = embedding_manager

    def retrieve(self,query:str,top_k:int = 5,score_threshold:float = 0.0,queue_filter=None)->List[Dict[str,Any]]:
        print(f"Retreving for query: {query}")
        print(f"Top K: {top_k}")
        print(f"Score Threshold: {score_threshold}")

        query_embedding = self.embedding_manager.generate_embedding([query])[0]

        try:
            results = self.vectorstore.collection.query(
                query_embeddings = [query_embedding.tolist()],
                n_results = top_k
            )

            retrieved_docs = []
            if results['documents'] and results['documents'][0]:
                documents = results['documents'][0]
                metadatas = results['metadatas'][0]
                distances = results['distances'][0]
                ids = results['ids'][0]

                for i,(doc_id,document,metadata,distance) in enumerate(zip(ids,documents,metadatas,distances)):
                    similarity_score = 1 - distance

                    if(similarity_score >= score_threshold):
                        retrieved_docs.append({
                            "id":doc_id,
                            "document":document,
                            "metadata":metadata,
                            "distance":distance,
                            "similarity_score":similarity_score,
                            "rank":i+1
                        })

                print(f"Retrieved Document {i+1}:")
                print(f"ID: {doc_id}")
                print(f"Document: {document}")
                print(f"Metadata: {metadata}")
                print(f"Distance: {distance}")
                print(f"Similarity Score: {similarity_score}")
                print(f"Rank: {i+1}")
                print("-" * 50)           

            else:
                print("No documents found.")

            return retrieved_docs

        except Exception as e:
            print(f"Error retrieving documents: {e}")
            return []


if __name__ == "__main__":
    # 1️⃣ Initialize embedder
    embedder = Embedder()

    # 2️⃣ Initialize vector store
    vectorstore = VectorStore()

    # 3️⃣ Create retriever
    retriever = RAGRetriever(vectorstore, embedder)

    # 4️⃣ Test query
    query = "What is machine learning?"

    results = retriever.retrieve(query, top_k=3, score_threshold=0.2)

    print("\nFinal Retrieved Results:")
    for r in results:
        print(r)            