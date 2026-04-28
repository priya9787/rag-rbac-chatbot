import os
from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_groq import ChatGroq
from dotenv import load_dotenv

from rbac import get_allowed_departments

PERSIST_DIR = "../vectorstore"

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")


# 🔹 Initialize LLM
def get_llm():
    return ChatGroq(
        model="llama-3.1-8b-instant"
    )


# 🔹 Load Vector DB
def get_vector_db():
    embedding = HuggingFaceEmbeddings(
        model_name="all-MiniLM-L6-v2"
    )

    vectordb = Chroma(
        persist_directory=PERSIST_DIR,
        embedding_function=embedding
    )

    return vectordb


# 🔹 Main RAG Function with RBAC
def rag_query(query, role):
    vectordb = get_vector_db()
    llm = get_llm()

    # Get allowed departments
    allowed_departments = get_allowed_departments(role)

    print("\n👤 Role:", role)
    print("🔐 Allowed Departments:", allowed_departments)

    # ✅ Apply RBAC inside vector search (IMPORTANT FIX)
    results = vectordb.similarity_search(
        query,
        k=3,
        filter={"department": {"$in": allowed_departments}}
    )

    # Debug: Check retrieved docs
    print("\n🔍 Retrieved Documents:")
    for doc in results:
        print(doc.metadata)

    # If no accessible docs
    if not results:
        return "❌ You do not have access to this information.", []

    # Build context
    context = "\n\n".join([doc.page_content for doc in results])

    # Prompt
    prompt = f"""
    You are a helpful assistant.

    Answer ONLY using the context below.
    If the answer is not in the context, say "I don't know".

    Also mention which department the answer is from.

    Context:
    {context}

    Question:
    {query}
    """

    # LLM response
    response = llm.invoke(prompt)

    return response.content, results


# 🔹 Test the pipeline
if __name__ == "__main__":
    query = "What is the total revenue?"

    # 🔁 Try different roles here
    role = "finance"
    # role = "employee"
    # role = "c_level"

    answer, docs = rag_query(query, role)

    print("\n🤖 Answer:\n", answer)

    print("\n📄 Sources:")
    for d in docs:
        print(d.metadata)