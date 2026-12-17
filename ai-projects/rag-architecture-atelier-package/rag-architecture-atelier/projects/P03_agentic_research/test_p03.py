import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from agentic_rag.pipeline import build_agent
def test_agent_loop():
    a = build_agent(); r = a.run('What is the salary of the chief executive officer?', 'admin')
    assert r.abstained and r.trace['iterations'] <= 4
    assert a.run('Who leads the team?', 'admin').trace['status'] == 'clarify'
