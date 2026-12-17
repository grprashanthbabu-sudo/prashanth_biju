from dataclasses import dataclass, field

@dataclass
class Step:
    tool: str
    query: str
    bind: str | None = None        # 'entity' = replace {entity} using the previous step's result

@dataclass
class AgentState:
    question: str
    role: str = "public"
    plan: list = field(default_factory=list)
    evidence: list = field(default_factory=list)       # accepted evidence (graded relevant)
    query_history: list = field(default_factory=list)
    trace: list = field(default_factory=list)
    iterations: int = 0
    tool_calls: int = 0
    last_entity: str | None = None
    status: str = "planning"        # planning | done | clarify | insufficient | budget_exhausted
    stop_reason: str = ""
