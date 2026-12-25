from app.services.document_loader import DocumentLoader
from app.services.vector_store import VectorStore


loader = DocumentLoader()

documents = loader.load("data/documents/sample.pdf")

chunks = loader.split(documents)

print(f"Total pages: {len(documents)}")
print(f"Total chunks: {len(chunks)}")

store = VectorStore()

store.add_documents(chunks)

print("Documents successfully indexed!")