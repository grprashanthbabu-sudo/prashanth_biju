"""OPTIONAL FastAPI wrapper (pip install fastapi uvicorn). Run:  uvicorn api.main:app
The role comes from the authenticated caller in production; here it is a header for demonstration ONLY."""
from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel
from ingestion.pipeline import ingest
from vector_rag.pipeline import VectorRAG
from graph_rag.pipeline import GraphRAG
from agentic_rag.pipeline import build_agent
from security.input_validation import InvalidQuery

app = FastAPI(title="RAG Architecture Atelier")
_, _chunks = ingest()
SYSTEMS = {"vector": VectorRAG(_chunks, mode="hybrid", use_rerank=True), "graph": GraphRAG(_chunks), "agentic": build_agent()}

class Ask(BaseModel):
    question: str
    architecture: str = "agentic"

@app.get("/health")
def health():
    return {"status": "ok", "architectures": sorted(SYSTEMS)}

@app.post("/ask")
def ask(body: Ask, x_role: str = Header(default="public")):
    system = SYSTEMS.get(body.architecture)
    if system is None:
        raise HTTPException(404, "unknown architecture")
    try:
        ans = system.run(body.question, x_role) if hasattr(system, "run") else system.answer(body.question, x_role)
    except InvalidQuery as e:
        raise HTTPException(422, str(e))
    except PermissionError as e:
        raise HTTPException(403, str(e))
    return {"answer": ans.text, "citations": ans.citations, "abstained": ans.abstained, "trace": ans.trace.get("trace", ans.trace)}
