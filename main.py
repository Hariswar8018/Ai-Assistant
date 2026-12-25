from app.services.rag import RAGService


def main():

    rag = RAGService()

    print("AI Knowledge Assistant")
    print("Type 'exit' to quit \n")

    while True:

        question = input("You: ")

        if question.lower() == "exit":
            break

        result = rag.generate(question)

        print("\nAI:", result["answer"])

        print("\nRetrieved sources:")

        for source in result["sources"]:

            print(
                f"[{source['id']}] "
                f"{source['title']} "
                f"- Page {source['page_label'] or source['page']}"
            )

        print("-" * 50)


if __name__ == "__main__":
    main()