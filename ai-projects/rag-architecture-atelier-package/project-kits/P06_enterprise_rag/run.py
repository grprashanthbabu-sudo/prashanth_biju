"""P06: Enterprise RAG architecture demo: permissions, validation, tracing and the benchmark."""
import sys; sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parents[1]))
from _common import show
from agentic_rag.pipeline import build_agent
from security.input_validation import InvalidQuery
from evaluation.benchmark import run, summarise

agent = build_agent()
q = "How many days of annual leave do employees get?"
for role in ("public", "hr"): show(agent.run(q, role), f"{q} [role={role}]")
for bad in ("", "x" * 2000):
    try: agent.run(bad, "public")
    except InvalidQuery as e: print("rejected invalid query:", e)
try: agent.run(q, "root")
except PermissionError as e: print("rejected unknown role:", e)
print("\nbenchmark (MEASURED ON THIS DATASET, 1 repeat; see reports/benchmark_results.md):")
for name, v in summarise(run(repeats=1)).items(): print(f"  {name:34s} correct={v['overall_correct']:.2f}")
