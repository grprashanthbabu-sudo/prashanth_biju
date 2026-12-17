import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import pytest
from agentic_rag.pipeline import build_agent
def test_boundaries():
    a = build_agent()
    with pytest.raises(PermissionError): a.run('hello there', 'root')
    assert all(e.access == 'public' for e in a.run('How many days of annual leave do employees get?', 'public').evidence if e.kind == 'chunk')
