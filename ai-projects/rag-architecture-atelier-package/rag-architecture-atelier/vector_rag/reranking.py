"""Mock cross-encoder: scores (query, chunk) pairs jointly by term coverage and bigram overlap. Deterministic stand-in for a real cross-encoder."""
from embeddings.provider import tokenize, canon

def _bigrams(t): return set(zip(t, t[1:]))

def rerank(query, scored_chunks, top=None):
    q = canon(tokenize(query)); qs = set(q); qb = _bigrams(q)
    out = []
    for c, _ in scored_chunks:
        t = canon(tokenize(c.text)); ts = set(t)
        cov = len(qs & ts) / len(qs) if qs else 0.0
        bg = len(qb & _bigrams(t)) / len(qb) if qb else 0.0
        out.append((c, round(0.7 * cov + 0.3 * bg, 4)))
    out.sort(key=lambda x: (-x[1], x[0].chunk_id))
    return out[:top] if top else out
