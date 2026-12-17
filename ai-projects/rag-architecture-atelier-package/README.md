# RAG Architecture Atelier: delivery package

| Path | What |
|---|---|
| `RAG_Architecture_Atelier.html` | The handbook: one offline file. 36 modules, 6 project pages, 24 diagrams, 16 labs, 41-question assessment. Open in a browser. |
| `rag-architecture-atelier/` | Reference Python repo (three architectures, hybrid, evaluation, security, optional API). Runs offline in deterministic mock mode. |
| `project-kits/` | Read-only copies of the six project folders (run them from the repo). |
| `reports/` | Comparison, methodology, benchmark, testing report, known limitations. |

## Verify
```bash
cd rag-architecture-atelier
pip install -r requirements.txt fastapi httpx
python -m pytest -q          # 65 tests
python -m evaluation.benchmark
```
All numbers come from mock components on a small synthetic fixture; read `reports/known_limitations.md` first.
