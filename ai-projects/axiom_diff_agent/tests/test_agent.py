import sys, subprocess, os
from decimal import Decimal as Dc
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import diff_agent as da

def S(*rows): return [dict(key=k, amount=a, cell=c, changed_at=t) for k, a, c, t in rows]
def Dt(*rows): return [dict(key=k, amount=a, cell=c) for k, a, c in rows]
def R(*rows): return [dict(cell=c, value=v) for c, v in rows]
def kinds(res, cell): return [f[0] for r in res if r["cell"] == cell for f in r["findings"]]

def test_clean_cell_has_no_gap():
    res = da.analyse(S(("a", "10", "C1", "")), Dt(("a", "10", "C1")), R(("C1", "10")))
    assert res[0]["ok"] and not res[0]["findings"]

def test_dropped_row_with_reject_reason():
    res = da.analyse(S(("a", "10", "C1", ""), ("b", "5", "C1", "")), Dt(("a", "10", "C1")), R(("C1", "10")), rejects=[dict(key="b", reason="bad code")])
    f = res[0]["findings"][0]
    assert f[0] == "dropped_row" and f[1] == Dc(-5) and "bad code" in f[2] and res[0]["gap"] == Dc(-5)

def test_duplicate_and_changed_amount():
    res = da.analyse(S(("a", "10", "C1", ""), ("b", "20", "C1", "")), Dt(("a", "10", "C1"), ("a", "10", "C1"), ("b", "25", "C1")), R(("C1", "45")))
    k = kinds(res, "C1")
    assert "duplicated_row" in k and "amount_changed" in k
    assert sum(f[1] for f in res[0]["findings"]) == res[0]["gap"] == Dc(15)

def test_misclassification_shows_on_both_cells():
    res = da.analyse(S(("a", "10", "C1", ""), ("b", "7", "C2", "")), Dt(("a", "10", "C2"), ("b", "7", "C2")), R(("C1", "0"), ("C2", "17")))
    assert "misclassified" in kinds(res, "C1") and "misclassified_in" in kinds(res, "C2")

def test_adjustment_explains_gap_and_sign_hint():
    adj = [dict(cell="C1", amount="-4", user="u", created="2026-01-01", comment="x", status="approved")]
    res = da.analyse(S(("a", "10", "C1", "")), Dt(("a", "10", "C1")), R(("C1", "6")), adjustments=adj)
    assert res[0]["adjustments"] == Dc(-4) and res[0]["residual"] == 0
    adj2 = [dict(cell="C1", amount="4", user="u", created="2026-01-01", comment="x", status="approved")]
    res2 = da.analyse(S(("a", "10", "C1", "")), Dt(("a", "10", "C1")), R(("C1", "6")), adjustments=adj2)
    assert "sign_hint" in kinds(res2, "C1") or res2[0]["residual"] != 0

def test_duplicate_and_pending_adjustment():
    adj = [dict(cell="C1", amount="3", user="u", created="2026-01-01", comment="Fix", status="approved")] * 2 + [dict(cell="C1", amount="9", user="u", created="2026-01-01", comment="p", status="pending")]
    res = da.analyse(S(("a", "10", "C1", "")), Dt(("a", "10", "C1")), R(("C1", "16")), adjustments=adj)
    k = kinds(res, "C1"); assert "duplicate_adjustment" in k and "adjustment_status" in k
    assert res[0]["adjustments"] == Dc(6)

def test_cell_logic_residual_when_nothing_else_explains():
    res = da.analyse(S(("a", "10", "C1", "")), Dt(("a", "10", "C1")), R(("C1", "13")))
    assert kinds(res, "C1")[0] == "cell_logic" and res[0]["residual"] == Dc(3)

def test_rounding_within_tolerance():
    res = da.analyse(S(("a", "10.00", "C1", "")), Dt(("a", "10.00", "C1")), R(("C1", "10.004")), tolerance=Dc("0.01"))
    assert res[0]["ok"]

def test_stale_adjustment():
    adj = [dict(cell="C1", amount="2", user="u", created="2026-01-01", comment="c", status="approved")]
    res = da.analyse(S(("a", "10", "C1", "2026-02-01")), Dt(("a", "10", "C1")), R(("C1", "12")), adjustments=adj)
    assert "stale_adjustment" in kinds(res, "C1")

def test_source_without_cell_column_still_checks_cell_vs_detail():
    src = [dict(key="a", amount="10", cell=None, changed_at=None)]
    res = da.analyse(src, Dt(("a", "10", "C1")), R(("C1", "12")))
    assert res[0]["residual"] == Dc(2)

def test_not_in_source():
    res = da.analyse(S(("a", "10", "C1", "")), Dt(("a", "10", "C1"), ("zz", "4", "C1")), R(("C1", "14")))
    assert "not_in_source" in kinds(res, "C1")

def test_cli_sample_and_missing_column(tmp_path):
    out = tmp_path / "o"
    cmd = [sys.executable, str(ROOT / "diff_agent.py"), "--source", str(ROOT / "sample/source.csv"), "--detail", str(ROOT / "sample/detail.csv"), "--report", str(ROOT / "sample/report.csv"),
           "--adjustments", str(ROOT / "sample/adjustments.csv"), "--rejects", str(ROOT / "sample/rejects.csv"), "--out", str(out)]
    r = subprocess.run(cmd, capture_output=True, text=True)
    assert r.returncode == 1 and "dropped_row" in r.stdout and (tmp_path / "o.csv").exists()
    bad = tmp_path / "bad.csv"; bad.write_text("x,y\n1,2\n")
    r = subprocess.run([sys.executable, str(ROOT / "diff_agent.py"), "--source", str(bad), "--detail", str(ROOT / "sample/detail.csv"), "--report", str(ROOT / "sample/report.csv")], capture_output=True, text=True)
    assert r.returncode != 0 and "missing required column" in (r.stderr + r.stdout)
