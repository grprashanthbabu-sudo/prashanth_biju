"""Rule-based evidence grader. Labels: relevant | partial | insufficient.
A step is 'relevant' only if ONE evidence item covers every focus term of the step's query (focus terms exclude question words).
An LLM grader is more flexible and also more expensive and non-deterministic."""
from dataclasses import dataclass
from embeddings.provider import tokenize, canon

INTENT = set("""get long many much number main current largest highest most total themes across rules hold does what which who when where how
executive resource organisation appear central""".split())
INTENT = set(canon(INTENT))              # compare in canonical (stemmed) form

def focus_terms(query: str) -> list:
    return [t for t in canon(tokenize(query)) if t not in INTENT]

@dataclass
class Grade:
    label: str
    coverage: float
    missing: list

def grade(query: str, evidence: list, lenient: bool = False) -> Grade:
    terms = sorted(set(focus_terms(query)))
    if not terms: return Grade("relevant", 1.0, [])
    if not evidence: return Grade("insufficient", 0.0, terms)
    best, best_missing = -1.0, terms
    for e in evidence:
        have = set(canon(tokenize(e.text)))
        miss = [t for t in terms if t not in have]
        cov = 1 - len(miss) / len(terms)
        if cov > best: best, best_missing = cov, miss
    need = 0.25 if lenient else 1.0
    label = "relevant" if best >= need else "partial" if best >= 0.5 else "insufficient"
    return Grade(label, round(best, 3), best_missing)
