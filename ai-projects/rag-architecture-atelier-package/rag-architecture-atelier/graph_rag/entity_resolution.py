"""Normalise names and merge duplicates. Resolution errors silently corrupt a graph, so keep the alias table inspectable."""
import re

def normalise(name: str) -> str:
    name = re.sub(r"^(The|A|An) ", "", name.strip())
    name = re.sub(r"^Dr\.? ", "", name)
    return re.sub(r"\s+", " ", name)

def build_aliases(entity_names) -> dict:
    """'Atlas' -> 'Project Atlas' when exactly one 'Project Atlas'-style entity ends with that word."""
    aliases, by_tail = {}, {}
    for n in entity_names:
        if n.startswith("Project "):
            by_tail.setdefault(n.split(" ", 1)[1], []).append(n)
    for tail, names in by_tail.items():
        if len(names) == 1:
            aliases[tail] = names[0]
    return aliases

def resolve_triples(triples):
    return [t.__class__(normalise(t.subject), t.predicate, normalise(t.object), t.chunk_id, t.confidence) for t in triples]
