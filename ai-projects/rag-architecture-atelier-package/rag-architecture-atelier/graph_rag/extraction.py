"""Rule-based triple extraction (deterministic, offline). A real system would use an LLM with a JSON schema;
either way the output is CANDIDATE triples that must be validated: extraction is never assumed correct."""
import re
from dataclasses import dataclass
from ingestion.chunking import split_sentences

ENT = r"(?:Dr\. )?[A-Z][A-Za-z0-9]*(?: [A-Z][A-Za-z0-9]*)*"
LIST = rf"(?:the )?({ENT})(?: and (?:the )?({ENT}))?"
PATTERNS = [  # (regex, handler) -> list of (subject, predicate, object)
    (re.compile(rf"(?P<s>{ENT})(?: division)? is led by (?P<o>{ENT})"), lambda m: [(m["o"], "leads", m["s"])]),
    (re.compile(rf"(?P<s>{ENT}) is owned by (?:the )?(?P<o>{ENT})"), lambda m: [(m["o"], "owns", m["s"])]),
    (re.compile(rf"(?P<s>{ENT})(?: division)? owns {LIST}"), lambda m: [(m["s"], "owns", o) for o in m.groups()[1:] if o]),
    (re.compile(rf"(?P<s>{ENT}) depends on {LIST}"), lambda m: [(m["s"], "depends_on", o) for o in m.groups()[1:] if o]),
    (re.compile(rf"(?P<s>{ENT}) builds (?P<o>{ENT})"), lambda m: [(m["s"], "builds", m["o"])]),
    (re.compile(rf"(?P<s>{ENT}) reports to (?P<o>{ENT})"), lambda m: [(m["s"], "reports_to", m["o"])]),
    (re.compile(rf"(?P<s>{ENT}) is headquartered in (?P<o>{ENT})"), lambda m: [(m["s"], "headquartered_in", m["o"])]),
    (re.compile(rf"(?P<s>{ENT}) outage disrupted the (?P<o>{ENT})"), lambda m: [(m["s"], "disrupted", m["o"])]),
    (re.compile(rf"Access to the (?P<o>{ENT}) is restricted to the (?P<s>{ENT})"), lambda m: [(m["s"], "can_access", m["o"])]),
]

@dataclass(frozen=True)
class Triple:
    subject: str
    predicate: str
    object: str
    chunk_id: str
    confidence: float = 0.9

def extract_from_chunk(chunk) -> list[Triple]:
    out = []
    for sent in split_sentences(chunk.text):
        for rx, fn in PATTERNS:
            for m in rx.finditer(sent):
                for s, p, o in fn(m):
                    out.append(Triple(s, p, o, chunk.chunk_id))
        m = re.search(rf"chief executive officer is (?P<o>{ENT})", sent)
        if m:                       # the company is the first entity of the document's first chunk (documented simplification)
            ents = re.findall(ENT, chunk.text)
            if ents:
                out.append(Triple(m["o"], "ceo_of", ents[0], chunk.chunk_id, 0.7))
    return out

def extract(chunks) -> list[Triple]:
    triples = []
    for c in chunks:
        triples.extend(extract_from_chunk(c))
    return triples
