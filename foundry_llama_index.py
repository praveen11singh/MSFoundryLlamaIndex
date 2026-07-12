from config import DATA_DIR
from document_loader import load_documents
from indexer import build_index, make_query_engine
from models import create_models


def main():
    create_models()

    import os

    files = [f for f in os.listdir(DATA_DIR)] if os.path.isdir(DATA_DIR) else []
    print(f"DATA_DIR = {os.path.abspath(DATA_DIR)}")
    print(f"Found {len(files)} entries: {files[:10]}{' ...' if len(files) > 10 else ''}")

    documents = load_documents(DATA_DIR)
    print(
        f"Loaded {len(documents)} document chunk(s) (per-page for PDFs), "
        f"total characters: {sum(len(d.text) for d in documents)}"
    )
    if documents:
        print("--- First chunk preview ---")
        print(documents[0].text[:300])

    index = build_index(documents)
    query_engine = make_query_engine(index, similarity_top_k=4)

    question = "Summarize the key points in these documents."
    response = query_engine.query(question)
    print("Q:", question)
    print("A:", response)

    print("\n--- Source nodes used ---")
    for node in response.source_nodes:
        print(f"- score={node.score:.3f} | {node.node.get_content()[:120]}...")


if __name__ == "__main__":
    main()
