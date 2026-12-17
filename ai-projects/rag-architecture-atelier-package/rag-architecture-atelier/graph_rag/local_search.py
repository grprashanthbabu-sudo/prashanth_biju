"""GraphRAG LOCAL search: link query entities, walk the neighbourhood, rank paths by relevance, build evidence."""
import networkx as nx
from embeddings.provider import tokenize, canon
from vector_rag.types import Evidence
from .graph_builder import verbalise, undirected

def _path_facts(kg, path):
    facts = []
    for a, b in zip(path, path[1:]):
        if kg.g.has_edge(a, b):
            d = next(iter(kg.g.get_edge_data(a, b).values())); facts.append((a, d["predicate"], b, d["chunk_id"]))
        else:
            d = next(iter(kg.g.get_edge_data(b, a).values())); facts.append((b, d["predicate"], a, d["chunk_id"]))
    return facts

def local_search(kg, query, max_depth=3, top_paths=3):
    seeds = kg.find_entities(query)
    if not seeds:
        return [], {"seeds": [], "paths": 0}
    q = set(canon(tokenize(query)))
    und = undirected(kg.g)
    scored = []
    for s in seeds:
        lengths = nx.single_source_shortest_path_length(und, s, cutoff=max_depth)
        for tgt, dist in lengths.items():
            if dist == 0:
                continue
            path = nx.shortest_path(und, s, tgt)
            facts = _path_facts(kg, path)
            words = set(canon(tokenize(" ".join(f"{a} {p.replace('_', ' ')} {b}" for a, p, b, _ in facts))))
            scored.append((len(q & words) - 0.05 * len(words), -dist, tgt, facts))
    scored.sort(key=lambda x: (-x[0], x[1], x[2]))
    evidence, used, n = [], set(), 0
    for sc, _, tgt, facts in scored:
        key = tuple((a, p, b) for a, p, b, _ in facts)
        if any(set(key) <= u for u in used):
            continue                               # skip paths already covered by a longer chosen path
        used.add(frozenset(key)); n += 1
        text = " ".join(verbalise(a, p, b) for a, p, b, _ in facts)
        refs = "graph:" + ">".join(f"{a}|{p}|{b}" for a, p, b, _ in facts)
        chunk_ids = sorted({c for *_, c in facts})
        evidence.append(Evidence(refs, text, round(sc, 3), "graph", None))
        for cid in chunk_ids:                      # provenance: the source passages behind each edge
            ch = kg.chunks[cid]
            evidence.append(Evidence(cid, ch.text, round(sc, 3), "chunk", ch.doc_id, ch.metadata.get("access", "public")))
        if n == top_paths:
            break
    return evidence, {"seeds": seeds, "paths": n}
