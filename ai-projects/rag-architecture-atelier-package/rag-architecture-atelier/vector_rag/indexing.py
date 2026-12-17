"""Exact (brute-force) vector index. Fine for thousands of chunks; use ANN (HNSW/IVF) beyond that."""
import json
import numpy as np

class VectorIndex:
    def __init__(self, embedder):
        self.embedder, self.chunks, self.matrix = embedder, [], None
    def add(self, chunks):
        if not chunks:
            return
        m = self.embedder.embed_many([c.text for c in chunks])
        self.matrix = m if self.matrix is None else np.vstack([self.matrix, m])
        self.chunks.extend(chunks)
    def delete_doc(self, doc_id):
        keep = [i for i, c in enumerate(self.chunks) if c.doc_id != doc_id]
        self.chunks = [self.chunks[i] for i in keep]
        self.matrix = self.matrix[keep] if keep else None
    def search(self, query, k=4, allowed=None):
        """Cosine similarity (vectors are unit length so dot product == cosine). `allowed` is an ACL filter applied BEFORE ranking."""
        if self.matrix is None:
            return []
        q = self.embedder.embed(query)
        sims = self.matrix @ q
        order = np.argsort(-sims, kind="stable")
        out = []
        for i in order:
            c = self.chunks[i]
            if allowed is not None and c.metadata.get("access", "public") not in allowed:
                continue
            out.append((c, float(sims[i])))
            if len(out) == k:
                break
        return out
    def __len__(self):
        return len(self.chunks)
