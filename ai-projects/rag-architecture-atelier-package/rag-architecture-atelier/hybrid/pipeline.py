from vector_rag.generation import MockLLM, ABSTAIN
from vector_rag.types import Evidence, Answer
from vector_rag.pipeline import VectorRAG
from graph_rag.pipeline import GraphRAG
from graph_rag.local_search import local_search
from graph_rag.global_search import global_search
from security.input_validation import validate_query
from security.permissions import allowed_levels
from ingestion.pipeline import ingest
from .fusion import fuse
from .retrieval_router import route

class HybridRAG:
    """Vector passages identify WHAT is relevant; graph traversal adds the connected entities and relations around it."""
    def __init__(self, chunks):
        self.vector = VectorRAG(chunks, mode="hybrid", use_rerank=True, top_k=4)
        self.graph = GraphRAG(chunks)
        self.llm = MockLLM(max_sentences=8, min_overlap=0.15, relative_cut=0.0)
    @classmethod
    def from_directory(cls, directory=None):
        return cls(ingest(directory)[1])
    def answer(self, query, role="public"):
        validate_query(query)
        plan, vec, gra = route(query, self.graph.kg), [], []
        if "vector" in plan:
            vec = [Evidence(c.chunk_id, c.text, s, "chunk", c.doc_id, c.metadata.get("access", "public")) for c, s in self.vector.retrieve(query, role=role)]
        ok = allowed_levels(role)
        if "graph_local" in plan:
            gra = [e for e in local_search(self.graph.kg, query)[0] if e.kind == "graph" or e.access in ok]
        if "graph_global" in plan:
            gra = global_search(self.graph.kg, query, reports=self.graph.reports)[0]
        ev = fuse(vec, gra)
        llm = MockLLM(max_sentences=6, min_overlap=0.12, relative_cut=0.0) if "graph_global" in plan else self.llm
        text, cites = llm.generate(query, ev)
        return Answer(text, cites, ev, text == ABSTAIN, {"architecture": "hybrid", "plan": plan})
