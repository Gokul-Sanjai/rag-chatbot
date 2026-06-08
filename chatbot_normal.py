import ollama

def normal_chat(question):
    stream = ollama.chat(
        model="llama3.2:1b",
        messages=[{"role": "user", "content": question}],
        stream=True,
        options={
            "num_ctx": 1024,
            "num_predict": 300,
            "num_thread": 4,
            "temperature": 0.7,
        }
    )

    for chunk in stream:
        yield chunk.message.content