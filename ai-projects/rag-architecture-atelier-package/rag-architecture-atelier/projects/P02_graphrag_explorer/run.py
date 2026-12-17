"""P02: GraphRAG Knowledge Explorer (mock mode)."""
import sys; sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parents[1]))
from _common import show, ROOT
from ingestion.pipeline import ingest
from graph_rag.pipeline import GraphRAG
from graph_rag.graph_store import save, to_cypher

_, chunks = ingest(); g = GraphRAG(chunks)
print(f"graph: {g.kg.g.number_of_nodes()} entities, {g.kg.g.number_of_edges()} relationships, {len(g.reports)} communities")
for r in g.reports: print(" ", r["id"], r["members"])
show(g.answer("Which team owns the service that Project Atlas depends on for navigation, and who leads that team?", "admin"), "local / multi-hop")
show(g.answer("What are the main themes across the strategy and operations documents?", "admin"), "global / thematic")
out = ROOT / "data" / "processed"; out.mkdir(exist_ok=True)
save(g.kg, out / "graph.json"); (out / "graph.cypher").write_text(to_cypher(g.kg), encoding="utf-8")
print("saved data/processed/graph.json and graph.cypher (Cypher is generated text; not executed here)")
