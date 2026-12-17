"""Rule-based planner (a real planner is usually an LLM; the contract is identical: question -> ordered steps).
It decomposes, binds pronouns and decides whether to ask for clarification instead of guessing."""
import re
from embeddings.provider import tokenize
from .router import choose_tool, AGG
from .state import Step

PRONOUN = {"it", "they", "them", "this", "that"}

def needs_clarification(q: str, kg) -> bool:
    t = set(tokenize(q))
    if t & AGG or "caused" in t:          # the plan does not depend on an unresolved reference
        return False
    return not kg.find_entities(q) and bool((t & PRONOUN) or "the team" in q.lower())

def plan(question: str, kg) -> list:
    q = question.strip().rstrip("?")
    t = set(tokenize(q))
    if "sql_query" and (t & {"largest", "highest"}) and "budget" in t:
        intent = "top_division_by_budget" if "division" in t else "largest_budget_project"
        rest = "who leads {entity}" if "who" in t and "leads" in t else "which service does {entity} depend on" if "service" in t else "tell me about {entity}"
        return [Step("sql_query", intent), Step("graph_local", rest, bind="entity")]
    if "status" in t and "caused" in t:                       # needs the cause first, then live status, then ownership
        return [Step("vector_search", "service that caused the incident"), Step("api_status", "{entity}", bind="entity"),
                Step("graph_local", "who owns {entity}", bind="entity")]
    parts = re.split(r",? and (?=(?:which|what|when|where) )", q)   # 'and who ... that team' keeps its reference, so it is NOT split
    steps, prev_entity = [], None
    for p in parts:
        ents = kg.find_entities(p)
        if prev_entity and not ents and re.search(r"\bit\b", p):
            p = re.sub(r"\bit\b", prev_entity, p)
            ents = [prev_entity]
        prev_entity = ents[0] if ents else prev_entity
        steps.append(Step(choose_tool(p, kg), p))
    return steps
