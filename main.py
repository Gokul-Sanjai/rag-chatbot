from chatbot_normal import normal_chat
from chatbot_rag import rag_chat

def chat_loop():

    print("\n🤖 AI Chatbot Comparison (Normal vs RAG)")
    print("Type 'exit' to stop\n")

    while True:

        question = input("You: ")

        if question.lower() == "exit":
            break

        print("\n--- Normal Chatbot ---")
        try:
            print(normal_chat(question))
        except Exception as e:
            print("Error:", e)

        print("\n--- RAG Chatbot ---")
        try:
            answer, sources = rag_chat(question)

            print(answer)

            print("\nSources:")
            for source in sources:
                print("-", source)

        except Exception as e:
            print("Error:", e)

        print("\n" + "-" * 50 + "\n")


if __name__ == "__main__":
    chat_loop()