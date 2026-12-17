"""P03: Agentic RAG Research Assistant (mock mode) with a printed trace."""
import sys; sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parents[1]))
from _common import show
from agentic_rag.pipeline import build_agent

agent = build_agent()
for q in ["Who leads the team that builds Project Atlas, and which division owns it?", "What is the salary of the chief executive officer?", "Who leads the team?"]:
    a = agent.run(q, "admin"); show(a, q)
    for t in a.trace["trace"]: print("   trace:", {k: v for k, v in t.items() if k in ("step", "tool", "query", "grade", "missing", "event")})
    print("   status:", a.trace["status"], "| iterations:", a.trace.get("iterations"))
