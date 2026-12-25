from app.services.llm import LLM 

def main():
    llm = LLM()

    while True:
        question = input("You : ")
        if question.lower == "exit":
            break 

        response = llm.generate(question)
        print(f"Ai : {response}")

if __name__ == "__main__":
    main()