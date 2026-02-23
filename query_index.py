import argparse
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings

INDEX_PATH = "faiss_index"
EMBED_MODEL = "sentence-transformers/all-MiniLM-L6-v2"


def load_index():
    embeddings = HuggingFaceEmbeddings(model_name=EMBED_MODEL)
    db = FAISS.load_local(INDEX_PATH, embeddings, allow_dangerous_deserialization=True)
    return db


def search(query: str, k: int = 4):
    db = load_index()
    results = db.similarity_search(query, k=k)

    print("\n=== QUERY ===")
    print(query)
    print("\n=== RESULTS ===")

    for i, doc in enumerate(results, 1):
        print(f"\n--- Result {i} ---")
        print("Source:", doc.metadata.get("source"))
        print("Chunk:", doc.metadata.get("chunk_id"))
        print("\nText:\n", doc.page_content[:800])


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("query", type=str, help="Search query")
    parser.add_argument("--k", type=int, default=4, help="Number of results")
    args = parser.parse_args()

    search(args.query, args.k)
