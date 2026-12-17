import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from ingestion.pipeline import ingest
from hybrid.pipeline import HybridRAG
def test_hybrid_plan():
    h = HybridRAG(ingest()[1]).answer('Who leads Team Falcon?', 'admin')
    assert h.trace['plan'] == ['vector', 'graph_local'] and 'Rohan Das' in h.text
