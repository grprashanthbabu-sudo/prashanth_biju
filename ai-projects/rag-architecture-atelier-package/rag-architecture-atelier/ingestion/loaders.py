"""Document loaders. Supported: .md .txt .json .csv. Unsupported types raise UnsupportedFileType."""
from dataclasses import dataclass, field
from pathlib import Path
import csv, json

class UnsupportedFileType(ValueError):
    pass

@dataclass
class Document:
    doc_id: str
    title: str
    text: str
    metadata: dict = field(default_factory=dict)

def _split_front_matter(raw: str):
    meta, lines = {}, raw.splitlines()
    while lines and ":" in lines[0] and lines[0].split(":")[0].strip() in {"access", "source", "version"}:
        k, v = lines.pop(0).split(":", 1)
        meta[k.strip()] = v.strip()
    return meta, "\n".join(lines).strip()

def load_file(path: Path) -> Document:
    path = Path(path)
    suffix = path.suffix.lower()
    doc_id = path.stem.split("_")[0]
    if suffix in {".md", ".txt"}:
        meta, text = _split_front_matter(path.read_text(encoding="utf-8"))
    elif suffix == ".json":
        text, meta = json.dumps(json.loads(path.read_text(encoding="utf-8")), indent=1), {}
    elif suffix == ".csv":
        with path.open(newline="", encoding="utf-8") as f:
            text, meta = "\n".join(", ".join(f"{k}={v}" for k, v in row.items()) for row in csv.DictReader(f)), {}
    else:
        raise UnsupportedFileType(f"unsupported file type: {suffix}")
    meta.setdefault("access", "public")
    meta["source"] = path.name
    return Document(doc_id=doc_id, title=path.stem, text=text, metadata=meta)

def load_directory(directory: Path, skip_unsupported: bool = True) -> list[Document]:
    docs = []
    for p in sorted(Path(directory).iterdir()):
        if p.is_file():
            try:
                docs.append(load_file(p))
            except UnsupportedFileType:
                if not skip_unsupported:
                    raise
    return docs
