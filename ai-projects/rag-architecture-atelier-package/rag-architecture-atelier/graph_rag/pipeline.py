from embeddings.provider import tokenize
from vector_rag.generation import MockLLM, ABSTAIN
from vector_rag.types import Answer
from security.input_validation import validate_query
from security.permissions import allowed_levels
from .graph_builder import KnowledgeGraph
from .local_search import local_search
from .global_search import global_search, build_reports

GLOBAL_CUES = {"themes", "theme", "overall", "across", "main", "central", "big", "picture", "summarise", "summarize", "trends"}

def is_global(query: str) -> bool:
    return bool(GLOBAL_CUES & set(tokenize(query)))

class GraphRAG:
    """GraphRAG: extract graph at index time; at query time choose LOCAL (entity-focused) or GLOBAL (corpus-wide) search."""
    def __init__(self, chunks, llm=None):
        self.kg = KnowledgeGraph.build(chunks)
        self.reports = build_reports(self.kg)
        self.llm = llm or MockLLM(max_sentences=8, relative_cut=0.0)
        self.llm_global = llm or MockLLM(max_sentences=6, min_overlap=0.12, relative_cut=0.0)   # broad questions overlap lexically less
    def retrieve(self, query, role="public"):
        ev, info = global_search(self.kg, query, reports=self.reports) if is_global(query) else local_search(self.kg, query)
        allowed = allowed_levels(role)
        return [e for e in ev if e.kind in ("graph", "summary") or e.access in allowed], info | {"strategy": "global" if is_global(query) else "local"}
    def answer(self, query, role="public"):
        validate_query(query)
        ev, info = self.retrieve(query, role)
        text, cites = (self.llm_global if info['strategy'] == 'global' else self.llm).generate(query, ev)
        return Answer(text, cites, ev, text == ABSTAIN, {"architecture": "graph_rag", **info})
