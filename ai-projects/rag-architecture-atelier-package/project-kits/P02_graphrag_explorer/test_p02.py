import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from ingestion.pipeline import ingest
from graph_rag.pipeline import GraphRAG
def test_multihop():
    g = GraphRAG(ingest()[1]); a = g.answer('Which team owns the service that Project Atlas depends on for navigation, and who leads that team?', 'admin')
    assert 'Sana Iqbal' in a.text and g.kg.g.number_of_nodes() == 26
