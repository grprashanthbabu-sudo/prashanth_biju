"""GraphRAG GLOBAL search: detect communities, build a report per community, answer by map-reduce over the reports.
The 'summary' here is EXTRACTIVE (member list + relation facts + source sentences). A real system asks an LLM to write it."""
import networkx as nx
from networkx.algorithms.community import greedy_modularity_communities
from .graph_builder import undirected
from embeddings.provider import tokenize, canon
from ingestion.chunking import split_sentences
from vector_rag.types import Evidence
from .graph_builder import verbalise

def detect_communities(kg):
    und = undirected(kg.g)
    comms = greedy_modularity_communities(und, weight=None)
    return [sorted(c) for c in sorted(comms, key=lambda c: (-len(c), sorted(c)[0]))]

def build_reports(kg):
    reports = []
    for i, members in enumerate(detect_communities(kg)):
        facts = [verbalise(u, d["predicate"], v) for u, v, d in kg.g.edges(data=True) if u in members and v in members]
        chunk_ids = sorted({cid for m in members for cid in kg.mentions.get(m, set())})
        sentences = []
        for cid in chunk_ids:
            ch = kg.chunks[cid]
            for s in split_sentences(ch.text):
                sentences.append((s, cid, ch.metadata.get("title", "")))
        reports.append({"id": f"community:{i}", "members": members, "facts": facts, "sentences": sentences, "chunks": chunk_ids,
                        "summary": f"Community {i} groups {len(members)} entities ({', '.join(members[:5])}{'...' if len(members) > 5 else ''}) linked by {len(facts)} relationships."})
    return reports

def global_search(kg, query, top_communities=3, per_community=2, reports=None):
    reports = reports or build_reports(kg)
    q = set(canon(tokenize(query)))
    def rscore(r):
        words = set(canon(tokenize(" ".join(r["facts"]) + " " + " ".join(s for s, _, _ in r["sentences"]) + " " + " ".join(t for _, _, t in r["sentences"]))))
        return len(q & words) / (len(q) or 1)
    ranked = sorted(reports, key=lambda r: (-rscore(r), r["id"]))[:top_communities]
    evidence = []
    for r in ranked:                                     # MAP: pick the best sentences of each community
        def sscore(item):
            s, _, title = item
            return len(q & set(canon(tokenize(s + " " + title)))) / (len(q) or 1)
        for s, cid, _ in sorted(r["sentences"], key=lambda it: (-sscore(it), it[1]))[:per_community]:
            evidence.append(Evidence(cid, s, round(sscore((s, cid, "")), 3), "chunk", cid.split("#")[0]))
        evidence.append(Evidence(r["id"], r["summary"], round(rscore(r), 3), "summary"))
    seen, merged = set(), []                             # REDUCE: de-duplicate across communities
    for e in evidence:
        if (e.ref, e.text) not in seen:
            seen.add((e.ref, e.text)); merged.append(e)
    return merged, {"communities": len(reports), "selected": [r["id"] for r in ranked]}
