import streamlit as st
from chatbot_normal import normal_chat
from chatbot_rag import rag_chat

st.set_page_config(
    page_title="AI RAG Comparison",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 AI vs RAG Chatbot Comparison")
st.markdown("Compare responses from a **Normal AI** and a **RAG-powered AI** side by side.")
st.divider()

if "history" not in st.session_state:
    st.session_state.history = []

question = st.text_input("💬 Ask a Question", placeholder="e.g. What are the academic regulations?")

if st.button("Ask", use_container_width=True):
    if question.strip():
        col1, col2 = st.columns(2)

        normal_answer = ""
        rag_answer = ""
        rag_sources = []

        with col1:
            st.subheader("🧠 Normal AI")
            try:
                response_container = st.empty()
                full_response = ""
                for chunk in normal_chat(question):
                    if chunk:
                        full_response += chunk
                        response_container.markdown(full_response)
                normal_answer = full_response
            except Exception as e:
                st.error(f"Error: {e}")
                normal_answer = f"Error: {e}"

        with col2:
            st.subheader("📄 RAG AI")
            try:
                response_container2 = st.empty()
                full_response2 = ""
                for chunk, sources in rag_chat(question):
                    if chunk:
                        full_response2 += chunk
                        response_container2.markdown(full_response2)
                        rag_sources = sources
                rag_answer = full_response2
                if rag_sources:
                    st.caption("📚 Sources: " + ", ".join(rag_sources))
            except Exception as e:
                st.error(f"Error: {e}")
                rag_answer = f"Error: {e}"

        st.session_state.history.append({
            "question": question,
            "normal": normal_answer,
            "rag": rag_answer,
            "sources": rag_sources
        })

    else:
        st.warning("⚠️ Please enter a question.")

if st.session_state.history:
    st.divider()
    st.subheader("🕓 Chat History")

    for entry in reversed(st.session_state.history):
        with st.expander(f"Q: {entry['question']}", expanded=False):
            col1, col2 = st.columns(2)
            with col1:
                st.markdown("**🧠 Normal AI**")
                st.write(entry["normal"])
            with col2:
                st.markdown("**📄 RAG AI**")
                st.write(entry["rag"])
                if entry["sources"]:
                    st.caption("📚 Sources: " + ", ".join(entry["sources"]))

    if st.button("🗑️ Clear History"):
        st.session_state.history = []
        st.rerun()