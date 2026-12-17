from dataclasses import dataclass, field

@dataclass
class Evidence:
    ref: str            # citable identifier: chunk id, "graph:<s>|<p>|<o>", "sql:<n>", "api:<service>"
    text: str
    score: float = 0.0
    kind: str = "chunk"  # chunk | graph | sql | api | web | summary
    doc_id: str | None = None
    access: str = "public"

@dataclass
class Answer:
    text: str
    citations: list = field(default_factory=list)
    evidence: list = field(default_factory=list)
    abstained: bool = False
    trace: dict = field(default_factory=dict)
