# Axiom report-vs-source difference agent

Finds **why one report cell differs from its source**. Deterministic, read-only, Python 3.8+ standard library only. Your data stays on your machine.

## What it does
For each report cell it checks `gap = report - expected_from_source` and splits it into:
1. **Manual adjustments** applied to the cell (and duplicates, pending status, wrong sign, stale vs. latest source change).
2. **Data-path differences by key**: row dropped (with the load-reject reason if you give a rejects export), row in the wrong cell, row duplicated by a join, amount rewritten by a rule, row not in source.
3. **Cell logic**: report value minus drill-down detail minus adjustments (formula, scaling, rounding, or an override not in your adjustments export).

Then it ranks causes by size and prints evidence rows. A person still confirms the fix.

## Inputs (CSV exports; column names configurable)
| File | Required columns | Notes |
|---|---|---|
| `--source` | `key`, `amount` | Optional `cell` (the cell each row should land in) and `changed_at`. Without `cell` it can only compare each cell to its own drill-down. |
| `--detail` | `key`, `amount`, `cell` | Drill-down rows exported from the cell(s). |
| `--report` | `cell`, `value` | Cell values from the report. |
| `--adjustments` | `cell`, `amount` | Optional `user`, `created`, `comment`, `status`. |
| `--rejects` | `key` | Optional `reason`. Load rejects for the batch. |

Your real column names differ? Use `--columns cols.json`, e.g. `{"source": {"key": "TRADE_ID", "amount": "NOTIONAL"}, "report": {"value": "CELL_VALUE"}}`.

How you export each file depends on your ControllerView setup (grid export, a database query on the underlying tables, or the load logs); use whatever your team already uses. This tool does not connect to Axiom.

## Run
```bash
python diff_agent.py --source source.csv --detail detail.csv --report report.csv \
   --adjustments adjustments.csv --rejects rejects.csv --out diff_report
python make_sample.py && python diff_agent.py --source sample/source.csv --detail sample/detail.csv --report sample/report.csv --adjustments sample/adjustments.csv --rejects sample/rejects.csv
python -m pytest -q
```
Outputs `diff_report.md` and `diff_report.csv`. Exit code 1 means at least one cell has a gap.

## Optional: plain-language summary from a local Ollama model
`--ollama-model <name>` sends the findings (not your raw files) to a model on `localhost:11434` for a short summary. **Not tested in this project**; check the output against the findings.

## Limits (please read)
- Only as good as the exports. If the source extract and the report use different scope, filters or mappings, mismatches will appear that are not errors.
- It cannot see inside Axiom rules. When it reports `cell_logic` or `amount_changed`, someone must open the rule or dependency view to find the exact rule.
- Findings can overlap (for example a misclassified row shows on two cells); effects are shown per cell.
- Tested only on synthetic data. Run it first on a cell you already understand.
- Treat exports as confidential regulatory data: keep them out of chat tools and shared drives.
