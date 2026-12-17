"""Cleaning and normalisation applied after loading."""
import re, hashlib

def normalise(text: str) -> str:
    text = text.replace(" ", " ")
    text = re.sub(r"[ \t]+", " ", text)
    return re.sub(r"\n{3,}", "\n\n", text).strip()

def content_hash(text: str) -> str:
    return hashlib.sha256(normalise(text).lower().encode()).hexdigest()[:16]

def deduplicate(docs):
    """Drop documents whose normalised content is identical (keeps first)."""
    seen, out = set(), []
    for d in docs:
        h = content_hash(d.text)
        if h not in seen:
            seen.add(h)
            out.append(d)
    return out
