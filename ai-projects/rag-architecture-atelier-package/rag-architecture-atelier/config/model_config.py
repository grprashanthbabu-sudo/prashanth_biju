"""Model selection. Real providers are OPTIONAL and need credentials or downloads (see README)."""
def get_embedder(mode: str = "mock"):
    if mode == "mock":
        from embeddings.provider import MockEmbedder
        return MockEmbedder()
    from embeddings.provider import SentenceTransformerEmbedder  # optional: pip install sentence-transformers
    return SentenceTransformerEmbedder()

def get_llm(mode: str = "mock"):
    if mode == "mock":
        from vector_rag.generation import MockLLM
        return MockLLM()
    raise NotImplementedError("Wire your provider's client here (OPTIONAL extension, needs credentials).")
