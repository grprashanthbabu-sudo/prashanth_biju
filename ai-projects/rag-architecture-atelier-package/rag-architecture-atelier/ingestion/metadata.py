def chunk_metadata(doc) -> dict:
    return {"source": doc.metadata.get("source"), "access": doc.metadata.get("access", "public"), "title": doc.title}
