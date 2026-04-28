import os
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

DATA_PATH = "../data"

def load_documents():
    documents = []

    for department in os.listdir(DATA_PATH):
        dept_path = os.path.join(DATA_PATH, department)

        if not os.path.isdir(dept_path):
            continue

        for file in os.listdir(dept_path):
            if file.endswith(".md" ) or file.endswith(".csv"):
                file_path = os.path.join(dept_path, file)

                loader = TextLoader(file_path,encoding="utf-8")
                docs = loader.load()

                # Add metadata
                for doc in docs:
                    doc.metadata["department"] = department

                documents.extend(docs)

    return documents


def split_documents(documents):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )
    return splitter.split_documents(documents)


if __name__ == "__main__":
    docs = load_documents()
    chunks = split_documents(docs)

    print(f"Total documents: {len(docs)}")
    print(f"Total chunks: {len(chunks)}")

    print("\nSample chunk:")
    print(chunks[0].page_content)
    print("\nMetadata:")
    print(chunks[0].metadata)