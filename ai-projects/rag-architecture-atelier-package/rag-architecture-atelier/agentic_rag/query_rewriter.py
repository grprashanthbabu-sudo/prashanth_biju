from embeddings.provider import SYN
from .router import FALLBACK

REVERSE = {}
for k, v in SYN.items():
    REVERSE.setdefault(v, []).append(k)

def rewrite(query, tool, missing, tried):
    """Return (new_query, new_tool) or None. Order: (1) expand with synonyms of missing terms, (2) switch to the fallback tool. Never repeats a tried pair."""
    expansions = [w for m in missing for w in REVERSE.get(m, [])[:2] if w not in query.lower().split()]   # never append a word twice
    if expansions:
        q2 = query + " " + " ".join(expansions)
        if (tool, q2) not in tried:
            return q2, tool
    alt = FALLBACK.get(tool)
    if alt and (alt, query) not in tried:
        return query, alt
    return None
