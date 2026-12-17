def tools_used(trace):
    return [t["tool"] for t in trace.get("trace", []) if "tool" in t and t.get("event") != "tool_error"]

def tool_selection_accuracy(trace, expected_tools):
    """Share of expected tool families that appear in the executed trace (vector/graph_local/graph_global/sql/api)."""
    used = {t.replace("_search", "").replace("_query", "").replace("_status", "") for t in tools_used(trace)}
    if not expected_tools: return 1.0 if not used else 0.0
    return sum(1 for e in expected_tools if e.replace("sql", "sql").replace("api", "api") in used) / len(expected_tools)

def stop_condition_correct(trace, answered, should_abstain):
    return (not answered) == should_abstain
