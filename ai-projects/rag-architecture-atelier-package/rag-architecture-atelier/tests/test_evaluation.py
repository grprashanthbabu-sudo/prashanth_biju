import math, pytest
from evaluation import retrieval_metrics as rm, answer_metrics as am, agent_metrics as ag
from evaluation.benchmark import run, summarise

R = ["a", "b", "c", "d"]; G = {"a", "c"}
def test_precision_recall_hit():
    assert rm.precision_at_k(R, G, 2) == 0.5 and rm.recall_at_k(R, G, 3) == 1.0 and rm.hit_rate(R, G, 1) == 1.0
def test_mrr_map_ndcg():
    assert rm.reciprocal_rank(["x", "a"], G) == 0.5
    assert abs(rm.average_precision(R, G) - (1 + 2 / 3) / 2) < 1e-9
    assert abs(rm.ndcg_at_k(R, G, 4) - (1 + 1 / math.log2(4)) / (1 + 1 / math.log2(3))) < 1e-9
def test_answer_metrics():
    assert am.keyword_correct("Meera Rao leads it", ["meera rao"]) and not am.keyword_correct("x", ["meera"])
    assert am.citation_precision(["a", "b"], {"a"}) == 0.5
    assert am.groundedness("Team Falcon builds Project Atlas. [d02#0]", ["Team Falcon builds Project Atlas."]) == 1.0
    assert am.groundedness("Quantum entanglement powers everything.", ["Team Falcon builds Project Atlas."]) == 0.0
def test_stop_condition_metric():
    assert ag.stop_condition_correct({}, answered=False, should_abstain=True)
def test_benchmark_is_deterministic_and_complete():
    r1, r2 = run(repeats=1), run(repeats=1)
    s1, s2 = summarise(r1), summarise(r2)
    for k in s1: assert s1[k]["overall_correct"] == s2[k]["overall_correct"]
    assert r1["n_questions"] == 24 and len(r1["systems"]) == 5
