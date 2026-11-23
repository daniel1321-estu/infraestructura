import chromadb

from src.config import load_settings


def get_collection(reset: bool = False):
    s = load_settings(require_secrets=False)
    client = chromadb.HttpClient(host=s.chroma_host, port=s.chroma_port)
    if reset:
        try:
            client.delete_collection(s.chroma_collection)
        except Exception:
            pass
    return client.get_or_create_collection(s.chroma_collection, metadata={"hnsw:space": "cosine"})
