from pathlib import Path
from config.settings import SETTINGS
from .loaders import load_directory
from .parsers import normalise, deduplicate
from .chunking import sentence_chunks
from .metadata import chunk_metadata

def ingest(directory: Path | None = None, max_words: int = SETTINGS.chunk_size):
    """load -> clean -> deduplicate -> chunk. Returns (documents, chunks)."""
    directory = directory or SETTINGS.data_dir / "raw"
    docs = deduplicate(load_directory(directory))
    chunks = []
    for d in docs:
        d.text = normalise(d.text)
        if not d.text:
            continue                       # empty documents are skipped, not indexed
        chunks.extend(sentence_chunks(d.doc_id, d.text, max_words, chunk_metadata(d)))
    return docs, chunks
