"""Framework-independent agent loop:  plan -> (route -> retrieve -> grade -> rewrite/fallback)* -> synthesise -> validate -> stop.
Every loop has hard limits (iterations, tool calls) so it cannot run forever."""
from config.settings import SETTINGS
from security.input_validation import validate_query
from security.permissions import allowed_levels
from vector_rag.generation import MockLLM, ABSTAIN
from vector_rag.types import Answer
from .state import AgentState
from . import planner, grader, query_rewriter

class AgenticRAG:
    def __init__(self, tools, kg, llm=None, max_iterations=SETTINGS.max_iterations, max_tool_calls=SETTINGS.max_tool_calls):
        self.tools, self.kg = tools, kg
        self.llm = llm or MockLLM(max_sentences=8, min_overlap=0.15, relative_cut=0.0)
        self.llm_global = llm or MockLLM(max_sentences=6, min_overlap=0.12, relative_cut=0.0)
        self.max_iterations, self.max_tool_calls = max_iterations, max_tool_calls
    @staticmethod
    def _args(tool, query):
        return {"query": query} if tool in ("vector_search", "graph_local", "graph_global", "web_search") else {"service": query} if tool == "api_status" else {"intent": query}
    def _entity_from(self, evidence, question_hint=""):
        for e in evidence:                                   # prefer SQL's first column, then the cause of an incident, then any entity
            if e.kind == "sql": return e.text.split("=")[1].split(",")[0].split(";")[0].strip()
        ents = self.kg.find_entities(" ".join(e.text for e in evidence))
        for u, v, d in self.kg.g.edges(data=True):
            if d["predicate"] == "disrupted" and u in ents: return u
        return ents[0] if ents else None
    def run(self, question, role="public") -> Answer:
        validate_query(question)
        allowed_levels(role)                      # reject unknown roles BEFORE any work (raises PermissionError)
        st = AgentState(question, role)
        if planner.needs_clarification(question, self.kg):
            st.status = "clarify"
            return Answer("Which entity do you mean? Please name the project, team or service.", [], [], True,
                          {"architecture": "agentic_rag", "status": "clarify", "trace": st.trace})
        st.plan = planner.plan(question, self.kg)
        all_ok = True
        for i, step in enumerate(st.plan):
            query = step.query
            if step.bind == "entity":
                ent = st.last_entity
                if ent is None:
                    all_ok = False; st.trace.append({"step": i, "event": "unbound entity"}); break
                query = query.replace("{entity}", ent)
            tool, tried, accepted = step.tool, set(), False
            while True:
                if st.iterations >= self.max_iterations or st.tool_calls >= self.max_tool_calls:
                    st.status, st.stop_reason = "budget_exhausted", "iteration or tool-call limit reached"; break
                tried.add((tool, query)); st.iterations += 1; st.tool_calls += 1; st.query_history.append((tool, query))
                res = self.tools.call(tool, self._args(tool, query), role)
                if not res.ok:
                    st.trace.append({"step": i, "tool": tool, "query": query, "event": "tool_error", "error": res.error})
                    alt = query_rewriter.FALLBACK.get(tool)
                    if alt and (alt, query) not in tried: tool = alt; continue          # fallback routing
                    break
                g = grader.grade(query if tool != "sql_query" and tool != "api_status" else query.replace("_", " "), res.evidence, lenient=(tool == "graph_global")) if tool not in ("sql_query", "api_status") else grader.Grade("relevant", 1.0, [])
                st.trace.append({"step": i, "tool": tool, "query": query, "n": len(res.evidence), "grade": g.label, "coverage": g.coverage, "missing": g.missing})
                if g.label == "relevant":
                    st.evidence.extend(res.evidence); st.last_entity = self._entity_from(res.evidence) or st.last_entity; accepted = True; break
                rw = query_rewriter.rewrite(query, tool, g.missing, tried)
                if rw is None: break
                query, tool = rw
            if not accepted:
                all_ok = False
                if st.status == "budget_exhausted": break
        if not all_ok:
            st.status = st.status if st.status == "budget_exhausted" else "insufficient"
            return Answer(ABSTAIN, [], st.evidence, True, {"architecture": "agentic_rag", "status": st.status, "iterations": st.iterations, "tool_calls": st.tool_calls, "trace": st.trace})
        llm = self.llm_global if any(s.tool == 'graph_global' for s in st.plan) else self.llm
        text, cites = llm.generate(question + " " + " ".join(s.query for s in st.plan if s.bind is None and s.tool != "sql_query"), st.evidence)
        refs = {e.ref for e in st.evidence}
        cites = [c for c in cites if c in refs]            # grounding validation: never cite what was not retrieved
        st.status = "done"
        if not cites:
            return Answer(ABSTAIN, [], st.evidence, True, {"architecture": "agentic_rag", "status": "insufficient", "iterations": st.iterations, "tool_calls": st.tool_calls, "trace": st.trace})
        return Answer(text, cites, st.evidence, False, {"architecture": "agentic_rag", "status": "done", "iterations": st.iterations, "tool_calls": st.tool_calls, "trace": st.trace})
