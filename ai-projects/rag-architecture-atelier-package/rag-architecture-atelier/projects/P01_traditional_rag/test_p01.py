import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from vector_rag.pipeline import VectorRAG
def test_acl_and_answer():
    r = VectorRAG.from_directory(mode='hybrid', use_rerank=True)
    assert '24' in r.answer('How many days of annual leave do employees get?', 'hr').text
    assert '24 days of annual leave' not in r.answer('How many days of annual leave do employees get?', 'public').text
