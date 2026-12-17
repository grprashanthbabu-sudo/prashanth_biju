import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from agentic_rag.pipeline import build_agent
def test_sql_then_graph():
    a = build_agent().run('Which project has the largest budget and which service does it depend on?', 'admin')
    assert 'Project Cedar' in a.text and 'Vision Service' in a.text
