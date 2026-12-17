import pytest
from agentic_rag.pipeline import build_agent
from agentic_rag.grader import grade
from agentic_rag.query_rewriter import rewrite
from agentic_rag.planner import plan, needs_clarification
from agentic_rag.tools import ToolRegistry
from vector_rag.types import Evidence
from security.safety import is_safe_select

@pytest.fixture(scope="module")
def agent(): return build_agent()

def test_plans_decompose_and_bind(agent):
    steps = plan("Who leads the team that builds Project Atlas, and which division owns it?", agent.kg)
    assert len(steps) == 2 and "Project Atlas" in steps[1].query

def test_tool_selection_by_question_type(agent):
    t = lambda q: [s.tool for s in plan(q, agent.kg)][0]
    assert t("What are the main themes across the documents?") == "graph_global"
    assert t("Which project has the largest budget and which service does it depend on?") == "sql_query"
    assert t("How many days of annual leave do employees get?") == "vector_search"
    assert t("Who leads Team Falcon?") == "graph_local"

def test_multisource_question(agent):
    a = agent.run("Which division has the highest total project budget and who leads it?", "admin")
    assert "Medical Devices" in a.text and "Lina Fernandes" in a.text and not a.abstained
    assert {t["tool"] for t in a.trace["trace"] if "tool" in t} >= {"sql_query", "graph_local"}

def test_live_status_through_api_tool(agent):
    a = agent.run("What is the current status of the service that caused the March 2025 incident and who owns it?", "admin")
    assert "degraded" in a.text and "Platform Team" in a.text

def test_ambiguous_question_asks_for_clarification(agent):
    a = agent.run("Who leads the team?", "admin")
    assert a.abstained and a.trace["status"] == "clarify" and a.trace["trace"] == []

def test_missing_information_abstains(agent):
    assert agent.run("What is the salary of the chief executive officer?", "admin").abstained

def test_grader_labels():
    ev = [Evidence("a", "Team Falcon builds Project Atlas.")]
    assert grade("Who builds Project Atlas", ev).label == "relevant"
    assert grade("Who builds Project Atlas budget", ev).label == "partial"
    assert grade("quantum banana", ev).label == "insufficient"

def test_rewriter_never_repeats_a_query():
    tried = {("vector_search", "who owns x")}
    assert rewrite("who owns x", "vector_search", ["owns"], tried)[1] != "vector_search" or rewrite("who owns x", "vector_search", ["owns"], tried)[0] != "who owns x"
    assert rewrite("q", "sql_query", [], {("sql_query", "q")}) is None

def test_iteration_limit_is_enforced():
    a = build_agent(max_iterations=1, max_tool_calls=1).run("What is the salary of the chief executive officer?", "admin")
    assert a.abstained and a.trace["iterations"] <= 1

def test_tool_failure_falls_back(agent):
    agent.tools.fail = {"vector_search"}
    try:
        a = agent.run("How many days of annual leave do employees get?", "admin")
        assert any(t.get("event") == "tool_error" for t in a.trace["trace"])
        assert any(t.get("tool") == "graph_local" for t in a.trace["trace"])
    finally:
        agent.tools.fail = set()

def test_tool_argument_validation(agent):
    assert not agent.tools.call("sql_query", {"intent": "DROP TABLE projects"}).ok
    assert not agent.tools.call("nonexistent", {}).ok
    assert not agent.tools.call("vector_search", {}).ok

def test_sql_guard():
    assert is_safe_select("SELECT * FROM projects")
    for bad in ("DELETE FROM projects", "SELECT 1; DROP TABLE projects", "SELECT * FROM projects -- x"):
        assert not is_safe_select(bad)

def test_web_search_disabled_by_default(agent):
    assert not agent.tools.call("web_search", {"query": "x"}).ok

def test_unauthorised_evidence_never_returned(agent):
    a = agent.run("How many days of annual leave do employees get?", "public")
    assert all(e.access == "public" for e in a.evidence if e.kind == "chunk")

def test_citations_are_grounded(agent):
    a = agent.run("Who leads the team that builds Project Atlas, and which division owns it?", "admin")
    assert set(a.citations) <= {e.ref for e in a.evidence}
