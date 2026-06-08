import ollama
from utils.rag import retrieve

def rag_chat(question):
    chunks, sources = retrieve(question)
    context = "\n\n".join(chunks)

    prompt = f"""You are a helpful and detailed assistant.
Using the context provided below, give a thorough and complete answer.
Elaborate on all relevant points found in the context.
If the context has multiple relevant points, explain each one clearly.
Do not give a one-line answer - provide a well-structured, detailed response.
If the answer is not in the context, say "I could not find this in the documents."

Context:
{context}

Question:
{question}

Detailed Answer:"""

    stream = ollama.chat(
        model="llama3.2:1b",
        messages=[{"role": "user", "content": prompt}],
        stream=True,
        options={
            "num_ctx": 1024,
            "num_predict": 300,
            "num_thread": 4,
            "temperature": 0.7,
        }
    )

    for chunk in stream:
        yield chunk.message.content, list(set(sources))