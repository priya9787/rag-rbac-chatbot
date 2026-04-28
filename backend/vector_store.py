from load_documents import load_documents, split_documents
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma

PERSIST_DIR = "../vectorstore"

def create_vector_store():
    documents = load_documents()
    chunks = split_documents(documents)

    print(f"Creating embeddings for {len(chunks)} chunks...")

    embedding = HuggingFaceEmbeddings(
        model_name="all-MiniLM-L6-v2"
    )

    vectordb = Chroma.from_documents(
        documents=chunks,
        embedding=embedding,
        persist_directory=PERSIST_DIR
    )

    # vectordb.persist()
    print("✅ Vector DB created successfully!")

if __name__ == "__main__":
    create_vector_store()