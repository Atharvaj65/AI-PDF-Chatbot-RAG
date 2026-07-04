from langchain_core.prompts import ChatPromptTemplate


def create_rag_chain(llm):

    prompt = ChatPromptTemplate.from_template(
        """
You are a helpful AI assistant.

Answer ONLY from the provided context.

If the answer is not present in the context,
say "I don't know."

Context:
{context}

Question:
{question}
"""
    )

    chain = prompt | llm

    return chain