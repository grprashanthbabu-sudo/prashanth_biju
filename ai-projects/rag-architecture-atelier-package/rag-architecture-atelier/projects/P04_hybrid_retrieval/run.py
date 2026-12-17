"""P04: Hybrid vector + graph retrieval vs each alone (mock mode)."""
import sys; sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parents[1]))
from _common import show
from ingestion.pipeline import ingest
from vector_rag.pipeline import VectorRAG
from graph_rag.pipeline import GraphRAG
from hybrid.pipeline import HybridRAG

_, chunks = ingest()
q = "Which team owns the service that Project Atlas depends on for navigation, and who leads that team?"
show(VectorRAG(chunks, mode="dense").answer(q, "admin"), "vector only")
show(GraphRAG(chunks).answer(q, "admin"), "graph only")
h = HybridRAG(chunks).answer(q, "admin"); show(h, "hybrid"); print("   router plan:", h.trace["plan"], "| fused evidence items:", len(h.evidence))
