"""Chunking strategies. Sizes are in WORDS here for clarity; production systems usually count tokens."""
from dataclasses import dataclass, field
import re

@dataclass
class Chunk:
    chunk_id: str
    doc_id: str
    text: str
    metadata: dict = field(default_factory=dict)
    parent_id: str | None = None

def split_sentences(text: str) -> list[str]:
    parts = re.split(r"(?<!\bDr\.)(?<=[.!?])\s+", text.strip())
    return [p.strip() for p in parts if p.strip()]

def fixed_chunks(doc_id, text, size=40, overlap=8, metadata=None):
    if size <= 0 or not (0 <= overlap < size):
        raise ValueError("require size > 0 and 0 <= overlap < size")
    words, step, out, i = text.split(), size - overlap, [], 0
    while i < len(words):
        out.append(Chunk(f"{doc_id}#{len(out)}", doc_id, " ".join(words[i:i + size]), dict(metadata or {})))
        if i + size >= len(words):
            break
        i += step
    return out

def sentence_chunks(doc_id, text, max_words=40, metadata=None):
    """Pack whole sentences until max_words; never cuts a sentence (unless a single sentence is longer)."""
    out, cur = [], []
    for s in split_sentences(text):
        if cur and sum(len(x.split()) for x in cur) + len(s.split()) > max_words:
            out.append(Chunk(f"{doc_id}#{len(out)}", doc_id, " ".join(cur), dict(metadata or {})))
            cur = []
        cur.append(s)
    if cur:
        out.append(Chunk(f"{doc_id}#{len(out)}", doc_id, " ".join(cur), dict(metadata or {})))
    return out

def parent_child_chunks(doc_id, text, child_words=20, metadata=None):
    """Small child chunks for matching, with the full document text as the parent returned to the LLM."""
    parent = Chunk(f"{doc_id}#parent", doc_id, text, dict(metadata or {}))
    kids = fixed_chunks(doc_id, text, size=child_words, overlap=0, metadata=metadata)
    for k in kids:
        k.parent_id = parent.chunk_id
        k.chunk_id = k.chunk_id.replace("#", "#c")
    return parent, kids
