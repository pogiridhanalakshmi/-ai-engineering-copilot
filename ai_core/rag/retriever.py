# ai_core/rag/retriever.py

from ai_core.rag.embedder import Embedder
from ai_core.rag.vector_store import VectorStore
from ai_core.rag.chunker import chunk_text


class Retriever:

    def __init__(self):
        self.embedder = Embedder()
        self.vector_store = None

    def index_document(self, text: str):
        chunks = chunk_text(text)
        embeddings = self.embedder.embed(chunks)

        self.vector_store = VectorStore(dimension=embeddings.shape[1])
        self.vector_store.add(embeddings, chunks)

    def retrieve(self, query: str, top_k: int = 5):
        query_embedding = self.embedder.embed([query])
        return self.vector_store.search(query_embedding, top_k)