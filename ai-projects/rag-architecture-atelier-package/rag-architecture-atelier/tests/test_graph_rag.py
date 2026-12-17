import json
import pytest
from graph_rag.extraction import extract_from_chunk, Triple
from graph_rag.graph_builder import KnowledgeGraph, validate
from graph_rag.graph_store import save, load, to_cypher
from graph_rag.local_search import local_search
from graph_rag.global_search import build_reports, detect_communities
from graph_rag.pipeline import GraphRAG
from evaluation.graph_metrics import triple_prf
from config.settings import SETTINGS
from ingestion.chunking import Chunk

def test_extraction_matches_gold_on_fixture(chunks):
    kg = KnowledgeGraph.build(chunks)
    gold = json.loads((SETTINGS.data_dir / "evaluation" / "gold_triples.json").read_text())
    m = triple_prf(kg.triples(), gold)
    assert m["recall"] == 1.0 and m["precision"] == 1.0, m

def test_extraction_is_not_assumed_correct():
    c = Chunk("t#0", "t", "Acme owns Acme. Bob leads Acme.")
    ts = validate(extract_from_chunk(c))
    assert all(t.subject != t.object for t in ts)                       # self-loop rejected

def test_alias_resolution(chunks):
    kg = KnowledgeGraph.build(chunks)
    assert kg.find_entities("tell me about Atlas") == ["Project Atlas"]

def test_graph_round_trip(chunks, tmp_path):
    kg = KnowledgeGraph.build(chunks); p = tmp_path / "g.json"; save(kg, p)
    assert sorted(load(p, chunks).triples()) == sorted(kg.triples())

def test_cypher_export_mentions_relationships(chunks):
    assert "-[:DEPENDS_ON" in to_cypher(KnowledgeGraph.build(chunks))

def test_local_search_multihop(chunks):
    kg = KnowledgeGraph.build(chunks)
    ev, info = local_search(kg, "Which team owns the service that Project Atlas depends on, and who leads that team?")
    assert "Sana Iqbal" in " ".join(e.text for e in ev) and info["seeds"] == ["Project Atlas"]

def test_communities_cover_all_nodes(chunks):
    kg = KnowledgeGraph.build(chunks)
    assert sorted(n for c in detect_communities(kg) for n in c) == sorted(kg.g.nodes)

def test_reports_have_provenance(chunks):
    assert all(r["chunks"] for r in build_reports(KnowledgeGraph.build(chunks)))

def test_local_and_global_strategy_selection(chunks):
    g = GraphRAG(chunks)
    assert g.answer("Who leads Team Falcon?", "admin").trace["strategy"] == "local"
    assert g.answer("What are the main themes across the documents?", "admin").trace["strategy"] == "global"

def test_cross_document_answer_with_provenance(chunks):
    a = GraphRAG(chunks).answer("Which team owns the service that Project Atlas depends on for navigation, and who leads that team?", "admin")
    assert "Platform Team" in a.text and "Sana Iqbal" in a.text and any(c.startswith("d") for c in a.citations)

def test_no_entity_means_abstain(chunks):
    assert GraphRAG(chunks).answer("What is the speed of light?", "admin").abstained
