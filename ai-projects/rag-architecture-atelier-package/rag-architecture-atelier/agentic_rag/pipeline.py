from ingestion.pipeline import ingest
from vector_rag.pipeline import VectorRAG
from graph_rag.pipeline import GraphRAG
from .tools import ToolRegistry
from .orchestrator import AgenticRAG

def build_agent(directory=None, **kw):
    _, chunks = ingest(directory)
    vec = VectorRAG(chunks, mode="hybrid", use_rerank=True, top_k=3)
    graph = GraphRAG(chunks)
    return AgenticRAG(ToolRegistry(vec, graph.kg), graph.kg, **kw)
