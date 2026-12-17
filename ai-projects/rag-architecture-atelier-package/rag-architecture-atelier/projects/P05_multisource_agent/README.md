# P05 — Multi-Source Enterprise Research Agent

## Problem statement
Answer questions that need a database, a status API and documents together.

## Learning objectives
Route across vector, graph, SQL and API tools and bind one step's result into the next.

## Architecture diagram and data flow
`Question -> plan with bindings -> sql_query / api_status / graph_local / vector_search -> grade -> merge -> answer`

(The full diagram is in the handbook.)

## Folder structure
Uses the shared packages: agentic_rag/tools.py, planner.py. Entry point: `projects/P05_multisource_agent/run.py`.

## Dependencies and setup
Python 3.10+. From the repository root:
```bash
python -m venv .venv && source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Run
```bash
python projects/P05_multisource_agent/run.py        # deterministic MOCK mode: no network, no credentials
python -m pytest projects/P05_multisource_agent     # project test
```

## Sample inputs and expected output
Inputs are inside `run.py`. Output captured from an actual run is in `expected_output.txt` (IMPLEMENTATION VERIFIED by `test_p05.py`).

## Evaluation
Run `python -m evaluation.benchmark` for the shared three-way benchmark (MEASURED ON THIS DATASET; tiny synthetic fixture).

## Failure modes
Wrong entity bound between steps; stale API data; unsupported SQL intent.

## Debugging
Check each step's tool, query and bound entity in the trace.

## Security notes
SQL is template-only and read-only; API results are untrusted data; web search is opt-in.

## Performance considerations
Sequential steps add latency; independent steps could run in parallel.

## Optional real-model extension (needs credentials or downloads; NOT tested here)
Swap `MockEmbedder`/`MockLLM` via `config/model_config.py`. Real providers change every number in the benchmark: re-measure.

## Acceptance checklist
- [ ] `python projects/P05_multisource_agent/run.py` runs offline and matches `expected_output.txt`
- [ ] `python -m pytest projects/P05_multisource_agent` passes
- [ ] Failure cases above reproduced and understood
- [ ] Nothing in the output is presented as a real-model result
