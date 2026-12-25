from langchain_chroma import Chroma

from app.config import Config
from app.services.embeddings import EmbeddingServices


class VectorStore:

    def __init__(self):
        self.embedding = EmbeddingServices()

        self.db = Chroma(
            collection_name="knowledge_base",
            embedding_function=self.embedding.model,
            persist_directory=Config.CHROMA_DB_PATH,
            collection_metadata={"hnsw:space": "cosine"}
        )

    def add_documents(self, documents):
        return self.db.add_documents(documents)

    def search(self, query: str, k: int = 4):
        return self.db.similarity_search(query, k=k)

    def get_retriever(self, k: int = 4):
        return self.db.as_retriever(
            search_kwargs={"k": k}
        )