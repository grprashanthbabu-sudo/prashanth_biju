# Testing report (run 2026-12-13)

## Repository (from the extracted ZIP)
| Check | Result |
|---|---|
| `python -m pytest -q` (ingestion, vector RAG, GraphRAG, agent, hybrid, evaluation, security, API, determinism, 6 projects) | **PASS: 65 passed** (output in `rag-architecture-atelier/reports/pytest_output.txt`) |
| Six `projects/P0x/run.py` outputs equal `expected_output.txt` (run with a different `PYTHONHASHSEED`) | **PASS** |
| Determinism across hash seeds (test) | **PASS** after a bug fix (see known limitations) |
| Benchmark reproduces the same scores on repeated runs | **PASS** (latency varies by run, as expected) |
| Failure tests: unknown role rejected, non-SELECT SQL rejected, injected instructions dropped, ACL blocks restricted chunks in every retriever, budgets stop the agent, abstention on missing information | **PASS** (inside the 65) |
| Real embedding/LLM adapters, Docker build, CI workflow, Neo4j execution of generated Cypher | **NOT RUN** |

## Handbook (Playwright, Chromium, 71 automated checks)
| Check | Result |
|---|---|
| 151 pages render, none empty, no leaked placeholders | PASS |
| Diagrams 1-24 all present | PASS |
| Labs 1-16 present, have controls, and respond to interaction without NaN/undefined | PASS |
| No console errors across all pages | PASS |
| No external network requests (every non-file request blocked) | PASS |
| Ctrl/Cmd+K opens and closes search; results appear | PASS |
| Theme toggle changes colours | PASS |
| Copy buttons present | PASS |
| No broken internal links; 36 module quizzes; 41-question assessment completes; decision tree reaches a recommendation; diagram nodes selectable | PASS |
| Mobile 360 px: no horizontal overflow on any page | PASS |
| No-JavaScript fallback: all pages readable | PASS |
| Print emulation: pages visible, white background; PDF generated | PASS |
| Firefox, Safari, screen readers, real phones | **NOT RUN** |
| Keyboard-only walk-through and colour-contrast audit by tool | **NOT RUN** (contrast checked by eye on dark and light themes) |
