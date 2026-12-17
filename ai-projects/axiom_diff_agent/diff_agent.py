"""Axiom report-vs-source difference agent (deterministic, stdlib only).

Takes CSV exports and, for each report cell with a gap, decomposes it:
    gap = report - expected_from_source
        = (report - detail - adjustments)      <- cell logic / rounding / unexplained
        + adjustments                          <- manual adjustments
        + (detail - source)                    <- data path: dropped, extra, duplicated, changed, misclassified rows
and names the biggest causes with evidence rows. It never changes any file.
"""
import csv, json, sys, argparse, os
from collections import defaultdict, Counter
from decimal import Decimal, InvalidOperation

DEFAULT_COLS = {
    "source":  {"key": "key", "amount": "amount", "cell": "cell", "changed_at": "changed_at"},
    "detail":  {"key": "key", "amount": "amount", "cell": "cell"},
    "report":  {"cell": "cell", "value": "value"},
    "adjustments": {"cell": "cell", "amount": "amount", "user": "user", "created": "created", "comment": "comment", "status": "status"},
    "rejects": {"key": "key", "reason": "reason"},
}
APPLIED = {"", "approved", "applied", "posted", "active"}

def D(x):
    try:
        return Decimal(str(x).replace(",", "").strip() or "0")
    except InvalidOperation:
        raise ValueError("not a number: %r" % x)

def read(path, cols):
    if not path or not os.path.exists(path):
        return None
    with open(path, newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    out = []
    for r in rows:
        out.append({k: (r.get(v) if v in r else None) for k, v in cols.items()})
    return out

def analyse(source, detail, report, adjustments=None, rejects=None, tolerance=Decimal("0.01"), cells=None):
    """Returns a list of per-cell result dicts."""
    src = {}
    src_dups = Counter()
    for r in source:
        src_dups[r["key"]] += 1
        src[r["key"]] = r
    have_src_cell = any(r.get("cell") for r in source)
    det_by_key = defaultdict(list)
    for r in detail:
        det_by_key[r["key"]].append(r)
    rej = {r["key"]: r.get("reason") for r in (rejects or [])}
    adj_by_cell = defaultdict(list)
    for a in (adjustments or []):
        adj_by_cell[a["cell"]].append(a)
    rep = {r["cell"]: D(r["value"]) for r in report}
    detail_cells = {r["cell"] for r in detail}
    results = []
    for cell in sorted(cells or (set(rep) | detail_cells)):
        R = rep.get(cell, Decimal(0))
        drows = [r for r in detail if r["cell"] == cell]
        Dsum = sum((D(r["amount"]) for r in drows), Decimal(0))
        adjs = adj_by_cell.get(cell, [])
        A = sum((D(a["amount"]) for a in adjs if (a.get("status") or "").lower() in APPLIED), Decimal(0))
        exp_keys = [k for k, r in src.items() if r.get("cell") == cell] if have_src_cell else sorted({r["key"] for r in drows})
        S = sum((D(src[k]["amount"]) for k in exp_keys), Decimal(0))
        gap = R - S
        f = []   # findings: (kind, amount_effect_on_report, text, evidence)
        # cell-level residual
        resid = R - Dsum - A
        if abs(resid) > tolerance:
            f.append(("cell_logic", resid, "Report value differs from drill-down detail plus applied adjustments: the cell has logic or an unlisted override beyond the detail rows (formula, rounding, scaling or an adjustment not in the export).", []))
        elif Decimal(0) < abs(resid) <= tolerance:
            f.append(("rounding", resid, "Tiny difference between cell and detail+adjustments: rounding.", []))
        # adjustments
        if A != 0 or adjs:
            ev = ["%s | %s | %s | %s | %s" % (a.get("created"), a.get("user"), a["amount"], a.get("status") or "(no status)", a.get("comment")) for a in adjs]
            f.append(("manual_adjustment", A, "Applied manual adjustments total %s on this cell." % A, ev))
            seen = Counter((a["amount"], (a.get("comment") or "").strip().lower()) for a in adjs)
            for (amt, com), n in seen.items():
                if n > 1:
                    f.append(("duplicate_adjustment", D(amt) * (n - 1), "Adjustment %s with the same comment entered %d times: possible double count." % (amt, n), []))
            for a in adjs:
                if (a.get("status") or "").lower() not in APPLIED:
                    f.append(("adjustment_status", Decimal(0), "Adjustment %s has status '%s' (not counted as applied): confirm whether the report included it." % (a["amount"], a.get("status")), []))
            if gap != 0 and A == -gap:
                f.append(("sign_hint", Decimal(0), "Adjustments total exactly the NEGATIVE of the gap: check the adjustment sign.", []))
            if have_src_cell:
                latest = max((src[k].get("changed_at") or "" for k in exp_keys), default="")
                for a in adjs:
                    if latest and a.get("created") and a["created"] < latest:
                        f.append(("stale_adjustment", Decimal(0), "Adjustment created %s is older than the latest source change %s: it may no longer match the data." % (a["created"], latest), []))
                        break
        # data path (key level)
        dp = Decimal(0)
        if have_src_cell:
            for k in exp_keys:
                rows = det_by_key.get(k, [])
                in_cell = [r for r in rows if r["cell"] == cell]
                s = D(src[k]["amount"])
                if not rows:
                    why = rej.get(k)
                    f.append(("dropped_row", -s, "Source row %s (%s) is missing from the report detail%s." % (k, s, (": rejected at load (%s)" % why) if k in rej else ": not rejected, so check joins, filters and scope"), [k]))
                    dp -= s
                elif not in_cell:
                    other = sorted({r["cell"] for r in rows})
                    f.append(("misclassified", -s, "Source row %s (%s) expected in this cell but landed in %s." % (k, s, ", ".join(other)), [k]))
                    dp -= s
                else:
                    tot = sum((D(r["amount"]) for r in in_cell), Decimal(0))
                    if len(in_cell) > 1:
                        f.append(("duplicated_row", tot - s, "Row %s appears %d times in the cell (join fan-out or double load); extra %s." % (k, len(in_cell), tot - s), [k]))
                        dp += tot - s
                    elif tot != s:
                        f.append(("amount_changed", tot - s, "Row %s changed from %s (source) to %s (report detail): find the rule that rewrites this field." % (k, s, tot), [k]))
                        dp += tot - s
        for r in drows:
            k = r["key"]
            if have_src_cell and k not in src:
                a_ = D(r["amount"])
                f.append(("not_in_source", a_, "Detail row %s (%s) has no source row: stale data, a test row, or a different source." % (k, a_), [k]))
                dp += a_
            elif have_src_cell and src.get(k, {}).get("cell") not in (None, "", cell):
                s = D(src[k]["amount"])
                f.append(("misclassified_in", s, "Row %s belongs to cell %s in source but sits in this cell." % (k, src[k]["cell"]), [k]))
                dp += s
        f.sort(key=lambda x: -abs(x[1]))
        results.append({"cell": cell, "report": R, "detail": Dsum, "adjustments": A, "source_expected": S, "gap": gap,
                        "residual": resid, "data_path": dp, "findings": f, "ok": abs(gap) <= tolerance})
    return results

def render(results, tolerance):
    L = ["# Report vs source difference analysis", ""]
    bad = [r for r in results if not r["ok"]]
    L.append("Cells checked: %d. Cells with a gap above %s: %d." % (len(results), tolerance, len(bad)))
    L.append("Read-only analysis of the exports you gave it. It points at causes with evidence rows; a person must confirm.")
    for r in bad:
        L += ["", "## Cell %s" % r["cell"], "",
              "| Report | Source expected | Gap | Drill-down detail | Applied adjustments | Unexplained in cell |", "|---|---|---|---|---|---|",
              "| %s | %s | **%s** | %s | %s | %s |" % (r["report"], r["source_expected"], r["gap"], r["detail"], r["adjustments"], r["residual"]), ""]
        if not r["findings"]:
            L.append("No cause found from the exports: the gap is not explained by adjustments, row-level differences or cell logic. Check the inputs (scope, filters, missing columns).")
        for i, (kind, amt, text, ev) in enumerate(r["findings"][:8], 1):
            L.append("%d. **%s** (effect %s): %s" % (i, kind, amt, text))
            for e in ev[:5]:
                L.append("   - `%s`" % e)
        tot = sum((x[1] for x in r["findings"] if x[0] not in ("duplicate_adjustment",)), Decimal(0))
        L.append("")
        L.append("Findings account for %s of the gap %s." % (tot, r["gap"]) + ("" if abs(tot - r["gap"]) <= tolerance else " The remainder is unexplained: add more exports (rejects, source change times) or inspect the rules."))
    return "\n".join(L) + "\n"

def to_csv(results, path):
    with open(path, "w", newline="") as f:
        w = csv.writer(f); w.writerow(["cell", "report", "source_expected", "gap", "detail", "adjustments", "residual", "finding_kind", "effect", "explanation"])
        for r in results:
            if r["ok"]: continue
            for kind, amt, text, ev in r["findings"] or [("none", "", "no cause found", [])]:
                w.writerow([r["cell"], r["report"], r["source_expected"], r["gap"], r["detail"], r["adjustments"], r["residual"], kind, amt, text])

def explain_with_ollama(markdown, model, host="http://localhost:11434"):
    """OPTIONAL: ask a LOCAL Ollama model to summarise the findings in plain words. Data never leaves the machine.
    Not run in the project's tests."""
    import urllib.request
    body = json.dumps({"model": model, "stream": False, "prompt": "Summarise these report-vs-source findings for a regulatory reporting analyst in 5 bullet points. Do not invent causes.\n\n" + markdown}).encode()
    req = urllib.request.Request(host + "/api/generate", body, {"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=120) as r:
        return json.loads(r.read()).get("response", "")

def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--source", required=True); ap.add_argument("--detail", required=True); ap.add_argument("--report", required=True)
    ap.add_argument("--adjustments"); ap.add_argument("--rejects")
    ap.add_argument("--columns", help="JSON file overriding column names, e.g. {\"source\": {\"key\": \"TRADE_ID\"}}")
    ap.add_argument("--cell", action="append", help="only these cells"); ap.add_argument("--tolerance", default="0.01")
    ap.add_argument("--out", default="diff_report"); ap.add_argument("--ollama-model")
    a = ap.parse_args(argv)
    cols = json.loads(json.dumps(DEFAULT_COLS))
    if a.columns:
        for sec, m in json.load(open(a.columns)).items():
            cols[sec].update(m)
    cols = {s: {k: v for k, v in m.items()} for s, m in cols.items()}
    # csv header -> logical name
    def load(path, sec):
        if not path: return None
        with open(path, newline="", encoding="utf-8-sig") as f:
            rows = list(csv.DictReader(f))
        need = {"source": ["key", "amount"], "detail": ["key", "amount", "cell"], "report": ["cell", "value"], "adjustments": ["cell", "amount"], "rejects": ["key"]}[sec]
        hdr = rows[0].keys() if rows else []
        for n in need:
            if cols[sec][n] not in hdr:
                sys.exit("%s file is missing required column '%s' (set it with --columns). Found: %s" % (sec, cols[sec][n], ", ".join(hdr)))
        return [{k: r.get(v) for k, v in cols[sec].items()} for r in rows]
    src, det, rep = load(a.source, "source"), load(a.detail, "detail"), load(a.report, "report")
    adj, rej = load(a.adjustments, "adjustments"), load(a.rejects, "rejects")
    tol = Decimal(a.tolerance)
    res = analyse(src, det, rep, adj, rej, tol, set(a.cell) if a.cell else None)
    md = render(res, tol)
    open(a.out + ".md", "w").write(md); to_csv(res, a.out + ".csv")
    print(md)
    if a.ollama_model:
        print("\n## Local model summary (verify against the findings above)\n" + explain_with_ollama(md, a.ollama_model))
    return 0 if all(r["ok"] for r in res) else 1

if __name__ == "__main__":
    sys.exit(main())
