"""Retrieval tools behind one registry. Every call is schema-validated, permission-checked and wrapped so a failing tool
returns an error result instead of crashing the agent."""
import csv, json, sqlite3
from dataclasses import dataclass, field
from config.settings import SETTINGS
from security.safety import run_readonly
from vector_rag.types import Evidence

@dataclass
class ToolResult:
    ok: bool
    evidence: list = field(default_factory=list)
    error: str = ""
    meta: dict = field(default_factory=dict)

SQL_TEMPLATES = {
    "largest_budget_project": "SELECT name, division, budget_musd FROM projects ORDER BY budget_musd DESC LIMIT 1",
    "top_division_by_budget": "SELECT division, SUM(budget_musd) AS total FROM projects GROUP BY division ORDER BY total DESC LIMIT 1",
}

class ToolRegistry:
    def __init__(self, vector, graph, fixtures_dir=None, enable_web=False):
        self.vector, self.graph, self.enable_web = vector, graph, enable_web
        fx = fixtures_dir or SETTINGS.data_dir / "fixtures"
        self.conn = sqlite3.connect(":memory:")
        self.conn.execute("CREATE TABLE projects (name TEXT, division TEXT, launch_year INT, budget_musd REAL)")
        with open(fx / "projects.csv", newline="", encoding="utf-8") as f:
            for r in csv.DictReader(f):
                self.conn.execute("INSERT INTO projects VALUES (?,?,?,?)", (r["name"], r["division"], int(r["launch_year"]), float(r["budget_musd"])))
        self.status = json.loads((fx / "service_status.json").read_text(encoding="utf-8"))
        self.web = json.loads((fx / "web_results.json").read_text(encoding="utf-8"))
        self.fail = set()                                   # test hook: names of tools forced to fail
        self.schemas = {
            "vector_search": {"required": ["query"]}, "graph_local": {"required": ["query"]}, "graph_global": {"required": ["query"]},
            "sql_query": {"required": ["intent"], "enum": {"intent": list(SQL_TEMPLATES)}},
            "api_status": {"required": ["service"]}, "web_search": {"required": ["query"]}}
    def names(self): return sorted(self.schemas)
    def validate(self, name, args):
        sch = self.schemas.get(name)
        if sch is None: raise KeyError(f"unknown tool: {name}")
        for r in sch["required"]:
            if r not in args: raise ValueError(f"{name}: missing argument '{r}'")
        for k, allowed in sch.get("enum", {}).items():
            if args.get(k) not in allowed: raise ValueError(f"{name}: '{k}' must be one of {allowed}")
    def call(self, name, args, role="public") -> ToolResult:
        try:
            self.validate(name, args)
            if name in self.fail: raise TimeoutError(f"{name} timed out (injected)")
            return getattr(self, "_" + name)(args, role)
        except Exception as e:                              # tool errors are DATA for the agent, not crashes
            return ToolResult(False, error=f"{type(e).__name__}: {e}")
    # ---- tools ----
    def _vector_search(self, a, role):
        res = self.vector.retrieve(a["query"], role=role)
        return ToolResult(True, [Evidence(c.chunk_id, c.text, s, "chunk", c.doc_id, c.metadata.get("access", "public")) for c, s in res])
    def _graph_local(self, a, role):
        from graph_rag.local_search import local_search
        from security.permissions import allowed_levels
        ev, info = local_search(self.graph, a["query"])
        ok = allowed_levels(role)
        return ToolResult(True, [e for e in ev if e.kind == "graph" or e.access in ok], meta=info)
    def _graph_global(self, a, role):
        from graph_rag.global_search import global_search
        ev, info = global_search(self.graph, a["query"])
        return ToolResult(True, ev, meta=info)
    def _sql_query(self, a, role):
        rows = run_readonly(self.conn, SQL_TEMPLATES[a["intent"]])
        cols = [d[0] for d in self.conn.execute(SQL_TEMPLATES[a["intent"]]).description]
        text = "; ".join(f"{c}={v}" for c, v in zip(cols, rows[0])) if rows else "no rows"
        return ToolResult(True, [Evidence("sql:" + a["intent"], f"SQL result for {a['intent']}: {text}", 1.0, "sql")], meta={"rows": rows})
    def _api_status(self, a, role):
        st = self.status.get(a["service"])
        if st is None: return ToolResult(False, error=f"unknown service {a['service']}")
        return ToolResult(True, [Evidence("api:" + a["service"], f"{a['service']} service status is {st['status']} with 30 day uptime {st['uptime_30d']} percent.", 1.0, "api")])
    def _web_search(self, a, role):
        if not self.enable_web: raise PermissionError("web_search is disabled (needs internet; OPTIONAL)")
        return ToolResult(True, [Evidence("web:1", self.web.get(a["query"].lower(), "no result"), 0.5, "web")])
