"""Embedding providers. MockEmbedder is deterministic, offline and hash-based (NOT a trained model)."""
import hashlib, math, re
import numpy as np

STOP = set("a an the of to in on for and or is are was were be by with as at from that this it its which who what how do does did has have had their they them his her can may will".split())
# tiny canonicalisation table so the mock 'dense' space can match paraphrases (illustrative stand-in for semantics)
SYN = {"automobile": "vehicle", "car": "vehicle", "salary": "pay", "wage": "pay", "wages": "pay", "holiday": "leave", "vacation": "leave",
       "boss": "lead", "leader": "lead", "leads": "lead", "led": "lead", "headquartered": "hq", "headquarters": "hq", "located": "hq",
       "outage": "incident", "incidents": "incident", "downtime": "incident", "depend": "depends", "dependency": "depends",
       "dependencies": "depends", "relies": "depends", "rely": "depends", "owner": "owns", "owned": "owns", "own": "owns",
       "certification": "certified", "certificate": "certified", "builds": "build", "built": "build", "reports": "report",
       "caused": "cause", "causes": "cause", "launched": "launch", "launches": "launch", "employees": "employee"}

def tokenize(text: str) -> list[str]:
    return re.findall(r"[a-z0-9]+", text.lower())

def _stem(t):
    t = SYN.get(t, t)
    if t.endswith("s") and len(t) > 3 and not t.endswith("ss"):    # crude plural stripping, applied identically to queries and documents
        t = SYN.get(t[:-1], t[:-1])
    return t

def canon(tokens):
    return [_stem(t) for t in tokens if t not in STOP]

def _h(s: str, mod: int):
    d = hashlib.md5(s.encode()).digest()
    return int.from_bytes(d[:4], "big") % mod, 1.0 if d[4] % 2 == 0 else -1.0

class MockEmbedder:
    name = "mock-hash-256"
    def __init__(self, dim: int = 256):
        self.dim = dim
    def embed(self, text: str) -> np.ndarray:
        v = np.zeros(self.dim)
        toks = canon(tokenize(text))
        for t in toks:
            i, s = _h("w:" + t, self.dim); v[i] += s
            for j in range(len(t) - 2):            # char trigrams give partial matching for word variants
                i, s = _h("g:" + t[j:j + 3], self.dim); v[i] += 0.3 * s
        n = np.linalg.norm(v)
        return v / n if n else v
    def embed_many(self, texts):
        return np.vstack([self.embed(t) for t in texts]) if texts else np.zeros((0, self.dim))

class SentenceTransformerEmbedder:
    """OPTIONAL real embedder. Requires `pip install sentence-transformers` and a model download. Not exercised by the tests."""
    def __init__(self, model="all-MiniLM-L6-v2"):
        from sentence_transformers import SentenceTransformer
        self.model = SentenceTransformer(model)
        self.dim = self.model.get_sentence_embedding_dimension()
    def embed(self, text):
        return self.model.encode([text], normalize_embeddings=True)[0]
    def embed_many(self, texts):
        return self.model.encode(list(texts), normalize_embeddings=True)
