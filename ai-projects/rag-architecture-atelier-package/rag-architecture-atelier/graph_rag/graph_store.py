"""Persistence: JSON file (default) and a Cypher export for Neo4j (the Cypher is generated text; it is NOT executed in the tests)."""
import json
from pathlib import Path
from .graph_builder import KnowledgeGraph

def save(kg: KnowledgeGraph, path):
    data = {"edges": [[u, d["predicate"], v, d["chunk_id"], d["confidence"]] for u, v, d in kg.g.edges(data=True)], "aliases": kg.aliases}
    Path(path).write_text(json.dumps(data, indent=1), encoding="utf-8")

def load(path, chunks) -> KnowledgeGraph:
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    kg = KnowledgeGraph(); kg.chunks = {c.chunk_id: c for c in chunks}
    for u, p, v, cid, conf in data["edges"]:
        kg.g.add_edge(u, v, predicate=p, chunk_id=cid, confidence=conf)
    kg.aliases = data["aliases"]; kg._link_mentions()
    return kg

def to_cypher(kg: KnowledgeGraph) -> str:
    lines = []
    for n in sorted(kg.g.nodes):
        lines.append(f"MERGE (:Entity {{name: {json.dumps(n)}}});")
    for u, d_v in sorted((u, v, d["predicate"]) for u, v, d in kg.g.edges(data=True)) if False else []:
        pass
    for u, v, d in sorted(kg.g.edges(data=True), key=lambda e: (e[0], e[2]["predicate"], e[1])):
        rel = d["predicate"].upper()
        lines.append(f"MATCH (a:Entity {{name: {json.dumps(u)}}}), (b:Entity {{name: {json.dumps(v)}}}) MERGE (a)-[:{rel} {{chunk: {json.dumps(d['chunk_id'])}}}]->(b);")
    return "\n".join(lines)
