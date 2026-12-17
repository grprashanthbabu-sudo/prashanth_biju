"""Controlled benchmark: the same documents, questions, role and (mock) model for every architecture.
Run:  python -m evaluation.benchmark        Writes reports/benchmark_results.json and reports/benchmark_results.md
All numbers describe THIS tiny synthetic fixture with deterministic mock components. They are not general performance claims."""
import json, time, statistics
from collections import defaultdict
from config.settings import SETTINGS
from ingestion.pipeline import ingest
from vector_rag.pipeline import VectorRAG
from graph_rag.pipeline import GraphRAG
from agentic_rag.pipeline import build_agent
from hybrid.pipeline import HybridRAG
from . import retrieval_metrics as rm, answer_metrics as am, graph_metrics as gm, agent_metrics as ag

def load_questions():
    return json.loads((SETTINGS.data_dir / "evaluation" / "questions.json").read_text(encoding="utf-8"))

def systems(directory=None):
    _, chunks = ingest(directory)
    vec = VectorRAG(chunks, mode="dense")
    gr = GraphRAG(chunks)
    return {"Traditional RAG (dense)": vec, "Traditional RAG (hybrid+rerank)": VectorRAG(chunks, mode="hybrid", use_rerank=True),
            "GraphRAG": gr, "Agentic RAG": build_agent(directory), "Hybrid vector+graph": HybridRAG(chunks)}, gr

def ask(system, q):
    return system.run(q, "admin") if hasattr(system, "run") else system.answer(q, "admin")

def estimate_tokens(ans, q):
    return len((q + " " + " ".join(e.text for e in ans.evidence)).split())   # words in prompt context: a crude proxy, NOT billed tokens

def run(directory=None, repeats=5):
    Q = load_questions(); sysm, graph = systems(directory)
    results = {}
    for name, system in sysm.items():
        rows = []
        for q in Q:
            times = []
            for _ in range(repeats):
                t0 = time.perf_counter(); ans = ask(system, q["question"]); times.append((time.perf_counter() - t0) * 1000)
            refs = [e.ref for e in ans.evidence]
            docs = am.doc_ids(refs)
            gold = set(q["gold_docs"])
            # for graph evidence, provenance chunks are included, so doc ids of chunks are comparable across systems
            rows.append({"id": q["id"], "category": q["category"], "abstain_expected": q["abstain"], "abstained": ans.abstained,
                         "correct": (ans.abstained == q["abstain"]) and (q["abstain"] or am.keyword_correct(ans.text, q["keywords"])),
                         "recall_docs": rm.recall_at_k(list(dict.fromkeys(docs)), gold, 99) if gold else None,
                         "cit_prec": am.citation_precision([c for c in ans.citations], set(refs)) if ans.citations else None,
                         "cit_recall": am.citation_recall(am.doc_ids(ans.citations), gold) if gold else None,
                         "grounded": am.groundedness(ans.text, [e.text for e in ans.evidence]) if not ans.abstained else None,
                         "latency_ms": statistics.median(times), "ctx_words": estimate_tokens(ans, q["question"]),
                         "iterations": ans.trace.get("iterations")})
        results[name] = rows
    gold_t = json.loads((SETTINGS.data_dir / "evaluation" / "gold_triples.json").read_text(encoding="utf-8"))
    return {"systems": results, "graph_extraction": {k: v for k, v in gm.triple_prf(graph.kg.triples(), gold_t).items()},
            "n_questions": len(Q), "n_docs": len(list(( SETTINGS.data_dir / "raw").glob("*.md"))), "repeats": repeats}

def summarise(res):
    out = {}
    for name, rows in res["systems"].items():
        by = defaultdict(list)
        for r in rows: by[r["category"]].append(r["correct"])
        rec = [r["recall_docs"] for r in rows if r["recall_docs"] is not None]
        out[name] = {"overall_correct": sum(r["correct"] for r in rows) / len(rows), "by_category": {c: sum(v) / len(v) for c, v in by.items()},
                     "mean_doc_recall": sum(rec) / len(rec) if rec else None, "median_latency_ms": statistics.median(r["latency_ms"] for r in rows),
                     "mean_ctx_words": statistics.mean(r["ctx_words"] for r in rows)}
    return out

def to_markdown(res):
    s = summarise(res); cats = ["direct", "single", "cross", "multihop", "global", "ambiguous", "missing", "multisource"]
    md = ["# Benchmark results (MEASURED ON THIS DATASET)", "",
          f"Dataset: {res['n_docs']} synthetic documents, {res['n_questions']} questions (3 per category), deterministic MOCK components, no network. Latency is the median of {res['repeats']} runs on one machine.",
          "These numbers say nothing about real documents, real models or real workloads.",
          "CAUTION: the mock planner, grader and extraction rules were developed while looking at these same 24 questions, so every score (the agent's most of all) is optimistic. Use a held-out question set before drawing conclusions.", "",
          "| System | Overall correct | Doc recall | Median latency (ms) | Mean context words |", "|---|---|---|---|---|"]
    for n, v in s.items():
        md.append(f"| {n} | {v['overall_correct']:.2f} | {v['mean_doc_recall']:.2f} | {v['median_latency_ms']:.2f} | {v['mean_ctx_words']:.0f} |")
    md += ["", "## Correct answers by category (fraction of 3)", "", "| System | " + " | ".join(cats) + " |", "|---|" + "---|" * len(cats)]
    for n, v in s.items():
        md.append(f"| {n} | " + " | ".join(f"{v['by_category'].get(c, 0):.2f}" for c in cats) + " |")
    g = res["graph_extraction"]
    md += ["", f"## Graph extraction vs gold triples: precision {g['precision']:.2f}, recall {g['recall']:.2f}, F1 {g['f1']:.2f}",
           "The extraction rules were written for this fixture, so a high score is expected and is NOT evidence of how an extractor performs on unseen text."]
    return "\n".join(md)

if __name__ == "__main__":
    res = run()
    out = SETTINGS.data_dir.parent / "reports"; out.mkdir(exist_ok=True)
    (out / "benchmark_results.json").write_text(json.dumps({"summary": summarise(res), **res}, indent=1), encoding="utf-8")
    (out / "benchmark_results.md").write_text(to_markdown(res), encoding="utf-8")
    print(to_markdown(res))
