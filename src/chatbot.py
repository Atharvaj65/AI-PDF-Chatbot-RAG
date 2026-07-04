from src.pdf_loader import load_pdf
from src.text_splitter import split_documents
from src.embeddings import get_embedding_model
from src.vector_store import create_vector_store
from src.retriever import get_retriever
from src.llm import get_llm
from src.rag_chain import create_rag_chain


def initialize_chatbot(pdf_path):

    # Load PDF
    docs = load_pdf(pdf_path)

    # Split PDF
    chunks = split_documents(docs)

    # Embeddings
    embeddings = get_embedding_model()

    # Vector Store
    vector_store = create_vector_store(chunks, embeddings)

    # Retriever
    retriever = get_retriever(vector_store)

    # LLM
    llm = get_llm()

    # RAG Chain
    chain = create_rag_chain(llm)

    return retriever, chain