"""P01: Traditional RAG Document Assistant (mock mode). Run:  python projects/P01_traditional_rag/run.py"""
import sys; sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parents[1]))
from _common import show
from vector_rag.pipeline import VectorRAG

rag = VectorRAG.from_directory(mode="hybrid", use_rerank=True)
print(f"indexed {len(rag.index)} chunks")
for q, role in [("How many days of annual leave do employees get?", "hr"), ("How many days of annual leave do employees get?", "public"),
                ("What caused the March 2025 Mapping Service outage?", "engineering"), ("What is the salary of the chief executive officer?", "admin")]:
    show(rag.answer(q, role), f"{q} [role={role}]")
