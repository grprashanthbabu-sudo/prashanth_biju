import re

def keyword_correct(answer_text, keywords):
    """Reference-based, deliberately simple: every gold keyword must appear. A real evaluation uses a rubric or LLM judge."""
    low = answer_text.lower()
    return all(k.lower() in low for k in keywords)

def citation_precision(cited_refs, supported_refs):
    return sum(1 for c in cited_refs if c in supported_refs) / len(cited_refs) if cited_refs else 0.0

def citation_recall(cited_doc_ids, gold_docs):
    return len(set(cited_doc_ids) & set(gold_docs)) / len(gold_docs) if gold_docs else 0.0

def doc_ids(refs):
    out = []
    for r in refs:
        if r.startswith("graph:") or r.startswith("sql:") or r.startswith("api:") or r.startswith("community:"):
            continue
        out.append(r.split("#")[0])
    return out

def abstained_correctly(abstained, should_abstain):
    return abstained == should_abstain

def groundedness(answer_text, evidence_texts):
    """Share of answer sentences whose content words are mostly present in the evidence (reference-free, lexical proxy)."""
    ev = set(re.findall(r"[a-z0-9]+", " ".join(evidence_texts).lower()))
    sents = [re.sub(r"\[[^\]]*\]", "", s) for s in re.split(r"(?<=[.!?])\s+", answer_text) if s.strip()]
    if not sents: return 0.0
    ok = 0
    for s in sents:
        words = [w for w in re.findall(r"[a-z0-9]+", s.lower()) if len(w) > 3]
        ok += 1 if not words or sum(w in ev for w in words) / len(words) >= 0.8 else 0
    return ok / len(sents)
