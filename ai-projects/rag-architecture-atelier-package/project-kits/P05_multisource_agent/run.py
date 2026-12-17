"""P05: Multi-source enterprise research agent: vector + graph + SQL + status API (web search stays disabled)."""
import sys; sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parents[1]))
from _common import show
from agentic_rag.pipeline import build_agent

agent = build_agent()
for q in ["Which project has the largest budget and which service does it depend on?",
          "Which division has the highest total project budget and who leads it?",
          "What is the current status of the service that caused the March 2025 incident and who owns it?"]:
    a = agent.run(q, "admin"); show(a, q)
    print("   tools:", [t["tool"] for t in a.trace["trace"] if "tool" in t])
print("\nweb_search enabled?", agent.tools.enable_web)
