# AI projects

| Folder | Contents |
|---|---|
| `html/` | Three standalone offline handbooks: `ai-course.html`, `AI_Systems_Atlas.html`, `Four_Pillars_of_Modern_AI.html`. Open in a browser. |
| `rag-architecture-atelier-package/` | The RAG Architecture Atelier: handbook HTML (teal theme), reference Python repo (65 tests), project kits, reports. See its README. |
| `axiom_diff_agent/` | Tool that explains why a report cell differs from its source, from CSV exports. See its README. |
| `prompts/` | RAG Atlas master prompts (v2, v5.1). |
| `handbook-src/` | Build sources for the Atelier handbook. **Not self-contained:** `build.py` uses absolute paths from the original workspace (`/home/claude/...`, the Atlas content folder, and `repo/rag-architecture-atelier`), so edit those paths before rebuilding. Keep for reference. |

Quick checks:
```bash
cd rag-architecture-atelier-package/rag-architecture-atelier && pip install -r requirements.txt fastapi httpx && python -m pytest -q
cd ../../axiom_diff_agent && python -m pytest -q
```
