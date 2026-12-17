import pytest
from pathlib import Path
from ingestion.loaders import load_file, load_directory, UnsupportedFileType, Document
from ingestion.chunking import fixed_chunks, sentence_chunks, parent_child_chunks, split_sentences
from ingestion.parsers import deduplicate
from ingestion.pipeline import ingest

def test_loads_all_fixture_documents(corpus):
    docs, chunks = corpus
    assert len(docs) == 14 and len(chunks) >= 14

def test_access_metadata_is_parsed(corpus):
    docs, _ = corpus
    assert {d.doc_id: d.metadata["access"] for d in docs}["d08"] == "hr"

def test_fixed_chunk_overlap_arithmetic():
    text = " ".join(f"w{i}" for i in range(100))
    ch = fixed_chunks("x", text, size=30, overlap=10)
    assert ch[0].text.split()[-10:] == ch[1].text.split()[:10]          # overlap is shared
    assert len(ch) == 5                                                  # stride 20: starts 0,20,40,60,80

def test_invalid_chunk_parameters():
    with pytest.raises(ValueError): fixed_chunks("x", "a b c", size=3, overlap=3)

def test_sentence_chunks_never_cut_sentences():
    for c in sentence_chunks("d", "One two three. Four five six. Seven eight nine.", max_words=6):
        assert c.text.endswith(".")

def test_dr_abbreviation_is_not_a_sentence_boundary():
    assert len(split_sentences("Dr. Lina Fernandes reports to Meera Rao. Next sentence.")) == 2

def test_parent_child_links():
    parent, kids = parent_child_chunks("d", " ".join(["w"] * 50), child_words=20)
    assert all(k.parent_id == parent.chunk_id for k in kids) and len(kids) == 3

def test_empty_and_unsupported_files(tmp_path):
    (tmp_path / "empty.md").write_text("access: public\n")
    (tmp_path / "bad.xyz").write_text("data")
    docs, chunks = ingest(tmp_path)
    assert chunks == []                                                  # empty doc skipped, unsupported file ignored
    with pytest.raises(UnsupportedFileType): load_file(tmp_path / "bad.xyz")

def test_duplicate_documents_removed(tmp_path):
    for n in ("a", "b"): (tmp_path / f"{n}_x.md").write_text("access: public\nSame text here.")
    assert len(deduplicate(load_directory(tmp_path))) == 1
