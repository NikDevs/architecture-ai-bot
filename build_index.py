import glob
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document

KB_DIR = "knowledge_base"
INDEX_DIR = "faiss_index"
EMBED_MODEL = "sentence-transformers/all-MiniLM-L6-v2"


def load_documents():
    docs = []

    for file in glob.glob(f"{KB_DIR}/**/*.txt", recursive=True) + \
                glob.glob(f"{KB_DIR}/**/*.md", recursive=True):

        loader = TextLoader(file, encoding="utf-8")
        file_docs = loader.load()

        for d in file_docs:
            d.metadata["source"] = file

        docs.extend(file_docs)

    return docs


def split_documents(docs):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=800,
        chunk_overlap=150
    )

    split_docs = []

    for doc in docs:
        chunks = splitter.split_text(doc.page_content)

        for i, chunk in enumerate(chunks):
            split_docs.append(
                Document(
                    page_content=chunk,
                    metadata={
                        "source": doc.metadata.get("source"),
                        "chunk_id": i,
                    },
                )
            )

    return split_docs


def build_index():
    print("Loading docs...")
    docs = load_documents()

    print("Splitting...")
    split_docs = split_documents(docs)

    print(f"Total chunks: {len(split_docs)}")

    embeddings = HuggingFaceEmbeddings(model_name=EMBED_MODEL)

    print("Building FAISS index...")
    vectorstore = FAISS.from_documents(split_docs, embeddings)

    vectorstore.save_local(INDEX_DIR)
    print("Index saved!")


if __name__ == "__main__":
    build_index()
