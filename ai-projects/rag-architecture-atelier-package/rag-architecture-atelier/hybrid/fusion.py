"""Evidence fusion for vector + graph retrieval: de-duplicate by reference, then merge by reciprocal-rank style weights."""
from vector_rag.types import Evidence

def fuse(vector_evidence, graph_evidence, k=60, top=10):
    scores, keep = {}, {}
    for lst in (vector_evidence, graph_evidence):
        for rank, e in enumerate(lst, 1):
            scores[e.ref] = scores.get(e.ref, 0.0) + 1.0 / (k + rank)
            keep.setdefault(e.ref, e)
    ranked = sorted(scores.items(), key=lambda kv: (-kv[1], kv[0]))
    return [Evidence(keep[r].ref, keep[r].text, round(s, 5), keep[r].kind, keep[r].doc_id, keep[r].access) for r, s in ranked][:top]
