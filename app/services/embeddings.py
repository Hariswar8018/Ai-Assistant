from langchain_huggingface import HuggingFaceEmbeddings

from app.config import Config

class EmbeddingServices:
    def __init__(self):
        self.model = HuggingFaceEmbeddings(
            model = Config.EMBEDDING_MODEL,
            model_kwargs = {
                "device":"cpu"
            },
            encode_kwargs={
                "normalize_embeddings":True
            }
        )
    
    def embed_query(self, text : str):
        return self.model.embed_query(text)
    
    def embed_documents(self, text : str ):
        return self.model.embed_documents(text)
