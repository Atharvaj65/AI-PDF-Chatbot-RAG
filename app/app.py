import streamlit as st
import tempfile

from src.chatbot import initialize_chatbot

st.set_page_config(
    page_title="AI PDF Chatbot",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 AI PDF Chatbot")

if "messages" not in st.session_state:
    st.session_state.messages = []

st.markdown("### Ask questions from your PDF using Gemini + LangChain + FAISS")

with st.sidebar:
    st.header("📂 Upload PDF")
    uploaded_file = st.file_uploader(
        "Choose a PDF",
        type="pdf"
    )

st.write("---")

question = st.text_input("💬 Ask a Question")

# Display previous chat
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if st.button("🚀 Ask"):

    if uploaded_file is None:
        st.warning("Please upload a PDF first.")

    elif question == "":
        st.warning("Please enter a question.")

    else:

        # Show user message
        st.session_state.messages.append(
            {
                "role": "user",
                "content": question
            }
        )

        with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp_file:
            tmp_file.write(uploaded_file.read())
            pdf_path = tmp_file.name

        st.success("✅ PDF Uploaded Successfully!")

        st.info("Creating AI Chatbot... Please wait.")

        retriever, chain = initialize_chatbot(pdf_path)

        st.success("✅ Chatbot Ready!")

        # Retrieve Relevant Chunks
        docs = retriever.invoke(question)

        context = "\n\n".join(
            [doc.page_content for doc in docs]
        )

        # Ask LLM
        response = chain.invoke(
            {
                "context": context,
                "question": question
            }
        )

        # Show assistant response
        with st.chat_message("assistant"):
            st.markdown(response.content)

            

        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": response.content
            }
        )