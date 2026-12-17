import math
from collections import Counter
import numpy as np
from embeddings.provider import tokenize, canon

class BM25:
    def __init__(self, chunks, k1=1.2, b=0.75):
        self.chunks, self.k1, self.b = chunks, k1, b
        self.docs = [Counter(canon(tokenize(c.text))) for c in chunks]
        self.len = [sum(d.values()) for d in self.docs]
        self.avg = (sum(self.len) / len(self.len)) if self.len else 0.0
        self.df = Counter(t for d in self.docs for t in d)
    def idf(self, t):
        n = len(self.docs)
        return math.log(1 + (n - self.df.get(t, 0) + 0.5) / (self.df.get(t, 0) + 0.5))
    def search(self, query, k=4, allowed=None):
        q, scores = canon(tokenize(query)), []
        for i, d in enumerate(self.docs):
            s = 0.0
            for t in q:
                f = d.get(t, 0)
                if f:
                    s += self.idf(t) * f * (self.k1 + 1) / (f + self.k1 * (1 - self.b + self.b * self.len[i] / (self.avg or 1)))
            scores.append(s)
        order = np.argsort(-np.array(scores), kind="stable")
        out = []
        for i in order:
            if scores[i] <= 0:
                break
            c = self.chunks[i]
            if allowed is not None and c.metadata.get("access", "public") not in allowed:
                continue
            out.append((c, float(scores[i])))
            if len(out) == k:
                break
        return out

def rrf(rankings, k=60, top=None):
    """Reciprocal Rank Fusion over ranked lists of chunks. score = sum 1/(k + rank)."""
    score, keep = Counter(), {}
    for lst in rankings:
        for rank, (c, _) in enumerate(lst, 1):
            score[c.chunk_id] += 1.0 / (k + rank)
            keep[c.chunk_id] = c
    ranked = sorted(score.items(), key=lambda kv: (-kv[1], kv[0]))
    return [(keep[i], s) for i, s in ranked][:top]

def mmr(query_vec, cand_vecs, lam=0.7, k=3):
    """Maximal marginal relevance: balance relevance to the query with diversity among selected items. Returns indices."""
    chosen, rest = [], list(range(len(cand_vecs)))
    while rest and len(chosen) < k:
        def val(i):
            rel = float(cand_vecs[i] @ query_vec)
            div = max((float(cand_vecs[i] @ cand_vecs[j]) for j in chosen), default=0.0)
            return lam * rel - (1 - lam) * div
        best = max(rest, key=val)
        chosen.append(best); rest.remove(best)
    return chosen
