from graph_rag.pipeline import is_global

def route(query, kg):
    """Which retrievers to run: global thematic -> graph global; entity-linked -> vector + graph local in parallel; else vector only."""
    if is_global(query): return ["graph_global"]
    return ["vector", "graph_local"] if kg.find_entities(query) else ["vector"]
