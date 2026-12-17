from hybrid.fusion import fuse
from hybrid.pipeline import HybridRAG
from hybrid.retrieval_router import route
from vector_rag.types import Evidence

def test_fusion_deduplicates_and_ranks():
    a = [Evidence("x", "t1"), Evidence("y", "t2")]; b = [Evidence("x", "t1"), Evidence("z", "t3")]
    out = fuse(a, b)
    assert [e.ref for e in out][0] == "x" and len(out) == 3

def test_router(chunks):
    h = HybridRAG(chunks)
    assert route("What are the main themes across the documents?", h.graph.kg) == ["graph_global"]
    assert route("Who leads Team Falcon?", h.graph.kg) == ["vector", "graph_local"]
    assert route("hello", h.graph.kg) == ["vector"]

def test_hybrid_answers_cross_document_question(chunks):
    a = HybridRAG(chunks).answer("Which team owns the service that Project Atlas depends on for navigation, and who leads that team?", "admin")
    assert "Platform Team" in a.text and "Sana Iqbal" in a.text
