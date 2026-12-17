from config.settings import SETTINGS
from embeddings.embedding_service import EmbeddingService
from ingestion.pipeline import ingest
from security.input_validation import validate_query
from security.permissions import allowed_levels
from .indexing import VectorIndex
from .retrieval import BM25, rrf
from .reranking import rerank
from .generation import MockLLM, ABSTAIN
from .types import Evidence, Answer

class VectorRAG:
    """Traditional RAG: query -> embed -> similarity search -> (rerank) -> context -> LLM -> cited answer."""
    def __init__(self, chunks, embedder=None, llm=None, mode="dense", use_rerank=False, top_k=SETTINGS.top_k, min_score=SETTINGS.min_score):
        self.embedder = embedder or EmbeddingService()
        self.index = VectorIndex(self.embedder); self.index.add(chunks)
        self.bm25 = BM25(chunks)
        self.llm, self.mode, self.use_rerank, self.top_k, self.min_score = llm or MockLLM(), mode, use_rerank, top_k, min_score
    @classmethod
    def from_directory(cls, directory=None, **kw):
        _, chunks = ingest(directory)
        return cls(chunks, **kw)
    def retrieve(self, query, k=None, role="public"):
        k, allowed = k or self.top_k, allowed_levels(role)
        dense = self.index.search(query, k=k * 2, allowed=allowed)
        if self.mode == "dense":
            res = dense
        elif self.mode == "sparse":
            res = self.bm25.search(query, k=k * 2, allowed=allowed)
        else:
            res = rrf([dense, self.bm25.search(query, k=k * 2, allowed=allowed)])
        if self.use_rerank:
            res = rerank(query, res)
        return res[:k]
    def answer(self, query, role="public"):
        validate_query(query)
        res = self.retrieve(query, role=role)
        if self.mode == "dense" and not self.use_rerank:
            res = [(c, s) for c, s in res if s >= self.min_score]
        ev = [Evidence(c.chunk_id, c.text, s, "chunk", c.doc_id, c.metadata.get("access", "public")) for c, s in res]
        text, cites = self.llm.generate(query, ev)
        return Answer(text, cites, ev, text == ABSTAIN, {"architecture": "vector_rag", "mode": self.mode, "retrieved": [e.ref for e in ev]})
