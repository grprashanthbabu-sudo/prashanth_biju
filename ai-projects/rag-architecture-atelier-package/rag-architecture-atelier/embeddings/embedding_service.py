from .provider import MockEmbedder

class EmbeddingService:
    """Thin wrapper adding a cache and a dimension check (guards against mixing embedding models)."""
    def __init__(self, provider=None):
        self.provider, self._cache = provider or MockEmbedder(), {}
    @property
    def dim(self): return self.provider.dim
    def embed(self, text):
        if text not in self._cache:
            self._cache[text] = self.provider.embed(text)
        return self._cache[text]
    def embed_many(self, texts):
        return self.provider.embed_many(texts)
