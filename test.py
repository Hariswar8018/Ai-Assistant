from app.services.vector_store import VectorStore


store = VectorStore()

results = store.search(
    "How can international students find jobs in Japan?",
    k=3
)

for i, document in enumerate(results):

    print(f"\nResult {i + 1}")

    print("Page:", document.metadata.get("page_label"))

    print(document.page_content)

    print("-" * 50)