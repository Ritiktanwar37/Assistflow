from rag.embedder import Embedder
from rag.vectorstore import VectorStore
from rag.retriever import RAGRetriever
from rag.cache import SemanticCache
from rag.llm import LLMGenerator


class RAGPipeline:

    def __init__(self):
        self.embedder = Embedder()
        self.vector_store = VectorStore()
        self.retriever = RAGRetriever(self.vector_store, self.embedder)
        self.cache = SemanticCache()
        self.llm = LLMGenerator()

    def generate_response(self, query, predicted_queue):

        query_embedding = self.embedder.generate_embedding([query])

        cached = self.cache.check_cache(query_embedding)
        if cached:
            print("Cache Hit ✅")
            return cached

        print("Cache Miss ❌ — Running LLM")

        results = self.retriever.retrieve(
            query,
            queue_filter=predicted_queue
        )

        documents = [r["document"] for r in results]
        context = "\n\n".join(documents)

        llm_output = self.llm.generate(query, context)

        self.cache.add_to_cache(query_embedding, llm_output)

        return llm_output