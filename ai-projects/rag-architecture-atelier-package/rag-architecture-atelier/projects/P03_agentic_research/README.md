# P03 — Agentic RAG Research Assistant

## Problem statement
Answer multi-step questions by planning, retrieving, grading evidence, rewriting queries and stopping within budget.

## Learning objectives
Implement the plan-retrieve-grade-rewrite loop without a framework.

## Architecture diagram and data flow
`Question -> plan -> route -> tool -> grade -> (rewrite / fallback)* -> synthesise -> validate -> stop`

(The full diagram is in the handbook.)

## Folder structure
Uses the shared packages: agentic_rag/. Entry point: `projects/P03_agentic_research/run.py`.

## Dependencies and setup
Python 3.10+. From the repository root:
```bash
python -m venv .venv && source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Run
```bash
python projects/P03_agentic_research/run.py        # deterministic MOCK mode: no network, no credentials
python -m pytest projects/P03_agentic_research     # project test
```

## Sample inputs and expected output
Inputs are inside `run.py`. Output captured from an actual run is in `expected_output.txt` (IMPLEMENTATION VERIFIED by `test_p03.py`).

## Evaluation
Run `python -m evaluation.benchmark` for the shared three-way benchmark (MEASURED ON THIS DATASET; tiny synthetic fixture).

## Failure modes
Grader too strict (abstains wrongly) or too lenient (accepts weak evidence); infinite rewriting (prevented by budgets).

## Debugging
Read `answer.trace['trace']`: each entry shows tool, query, grade and missing terms.

## Security notes
Tool arguments are schema-validated; the SQL tool only accepts read-only templates; web search is disabled by default.

## Performance considerations
Each loop iteration is a tool call (and in a real system an LLM call).

## Optional real-model extension (needs credentials or downloads; NOT tested here)
Swap `MockEmbedder`/`MockLLM` via `config/model_config.py`. Real providers change every number in the benchmark: re-measure.

## Acceptance checklist
- [ ] `python projects/P03_agentic_research/run.py` runs offline and matches `expected_output.txt`
- [ ] `python -m pytest projects/P03_agentic_research` passes
- [ ] Failure cases above reproduced and understood
- [ ] Nothing in the output is presented as a real-model result
