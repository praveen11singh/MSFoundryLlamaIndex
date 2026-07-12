from llama_index.core import VectorStoreIndex


def build_index(documents):
    return VectorStoreIndex.from_documents(documents, show_progress=True)


def make_query_engine(index, similarity_top_k=4):
    return index.as_query_engine(similarity_top_k=similarity_top_k)
