from embeddings.provider import tokenize

THEMATIC = {"themes", "theme", "overall", "across", "main", "central", "summarise", "summarize", "trends"}
AGG = {"largest", "highest", "budget", "total", "average", "lowest"}
RELATION = {"depends", "depend", "owns", "owned", "leads", "lead", "led", "reports", "report", "builds", "builds", "team", "division", "executive"}
FALLBACK = {"vector_search": "graph_local", "graph_local": "vector_search", "graph_global": "vector_search", "sql_query": None, "api_status": None}

def choose_tool(query: str, kg) -> str:
    t = set(tokenize(query))
    if t & THEMATIC: return "graph_global"
    if t & AGG: return "sql_query"
    if kg.find_entities(query) and (t & RELATION): return "graph_local"
    return "vector_search"
