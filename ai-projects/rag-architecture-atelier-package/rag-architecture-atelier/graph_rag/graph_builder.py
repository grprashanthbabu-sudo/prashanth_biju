import re
import networkx as nx
from .extraction import extract
from .entity_resolution import resolve_triples, build_aliases

VERB = {"owns": "owns", "depends_on": "depends on", "leads": "leads", "reports_to": "reports to", "builds": "builds",
        "ceo_of": "is the CEO of", "headquartered_in": "is headquartered in", "disrupted": "disrupted", "can_access": "can access"}

def verbalise(s, p, o) -> str:
    return f"{s} {VERB.get(p, p)} {o}."

def validate(triples):
    """Drop self-loops, empty or unknown-predicate triples and exact duplicates (keeps first provenance)."""
    seen, ok = set(), []
    for t in triples:
        key = (t.subject, t.predicate, t.object)
        if not t.subject or not t.object or t.subject == t.object or t.predicate not in VERB or key in seen:
            continue
        seen.add(key); ok.append(t)
    return ok

def undirected(g):
    """Deterministic undirected copy: nodes and edges inserted in sorted order (networkx's own view iterates sets, so order varies with PYTHONHASHSEED)."""
    u = nx.Graph()
    u.add_nodes_from(sorted(g.nodes))
    u.add_edges_from(sorted({tuple(sorted((a, b))) for a, b in g.edges()}))
    return u

class KnowledgeGraph:
    def __init__(self):
        self.g = nx.MultiDiGraph()
        self.aliases, self.mentions = {}, {}       # alias -> entity ; entity -> set(chunk_id)
        self.chunks = {}
    @classmethod
    def build(cls, chunks):
        kg = cls()
        kg.chunks = {c.chunk_id: c for c in chunks}
        triples = validate(resolve_triples(extract(chunks)))
        for t in sorted(triples, key=lambda t: (t.chunk_id, t.subject, t.predicate, t.object)):
            kg.g.add_edge(t.subject, t.object, predicate=t.predicate, chunk_id=t.chunk_id, confidence=t.confidence)
        kg.aliases = build_aliases(kg.g.nodes)
        kg._link_mentions()
        return kg
    def _link_mentions(self):
        names = sorted(list(self.g.nodes) + list(self.aliases), key=len, reverse=True)
        for c in self.chunks.values():
            for n in names:
                if re.search(rf"\b{re.escape(n)}\b", c.text):
                    self.mentions.setdefault(self.aliases.get(n, n), set()).add(c.chunk_id)
    def triples(self):
        return [(u, d["predicate"], v) for u, v, d in self.g.edges(data=True)]
    def find_entities(self, text):
        found = []
        for n in sorted(list(self.g.nodes) + list(self.aliases), key=len, reverse=True):
            if re.search(rf"\b{re.escape(n)}\b", text) and not any(n in f for f in found):
                found.append(n)
        return list(dict.fromkeys(self.aliases.get(n, n) for n in found))
