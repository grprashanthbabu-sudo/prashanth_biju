"""MockLLM: an EXTRACTIVE stand-in. It selects supporting sentences from the context and cites them.
It does not reason or paraphrase. It also drops sentences that look like injected instructions (see security/safety.py)."""
import re
from embeddings.provider import tokenize, canon
from security.safety import looks_like_injection

ABSTAIN = "I cannot find this in the provided sources."

from ingestion.chunking import split_sentences as _sentences

class MockLLM:
    def __init__(self, max_sentences=3, min_overlap=0.25, relative_cut=0.5):
        self.max_sentences, self.min_overlap, self.relative_cut = max_sentences, min_overlap, relative_cut
    def generate(self, question, evidence):
        q = set(canon(tokenize(question)))
        cands = []
        for ev in evidence:
            for s in _sentences(ev.text):
                if looks_like_injection(s):
                    continue                         # retrieved text is untrusted data, never instructions
                st = set(canon(tokenize(s)))
                ov = len(q & st) / len(q) if q else 0
                if ov >= self.min_overlap:
                    cands.append((ov + (0.2 if ev.kind == 'graph' else 0.0), ev.ref, s))   # graph paths are already query-ranked: small prior
        cands.sort(key=lambda x: (-x[0], x[1], x[2]))
        if cands:   # keep only sentences close to the best match (relative_cut=0 keeps all above min_overlap)
            cands = [c for c in cands if c[0] >= self.relative_cut * cands[0][0]]
        seen, picked = set(), []
        for ov, ref, s in cands:
            if s not in seen:
                seen.add(s); picked.append((ref, s))
            if len(picked) == self.max_sentences:
                break
        if not picked:
            return ABSTAIN, []
        text = " ".join(f"{s} [{ref}]" for ref, s in picked)
        return text, sorted({ref for ref, _ in picked})
