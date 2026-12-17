"""Writes small SYNTHETIC sample exports (no real data) that contain every kind of difference."""
import csv, os
d = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sample"); os.makedirs(d, exist_ok=True)
def w(n, hdr, rows):
    with open(os.path.join(d, n), "w", newline="") as f:
        c = csv.writer(f); c.writerow(hdr); c.writerows(rows)
w("source.csv", ["key", "amount", "cell", "changed_at"], [
 ("T1", 100, "C010", "2026-12-01"), ("T2", 200, "C010", "2026-12-01"), ("T3", 300, "C010", "2026-12-01"),   # C010: T3 dropped (rejected)
 ("T4", 50, "C020", "2026-12-01"), ("T5", 70, "C020", "2026-12-01"),                                        # C020: T5 lands in C030
 ("T6", 400, "C030", "2026-12-01"),                                                                         # C030: T6 duplicated by a join
 ("T7", 500, "C040", "2026-12-10"),                                                                         # C040: adjustment is stale
 ("T8", 1000, "C050", "2026-12-01")])                                                                       # C050: all fine
w("detail.csv", ["key", "amount", "cell"], [
 ("T1", 100, "C010"), ("T2", 200, "C010"), ("T4", 50, "C020"), ("T5", 70, "C030"),
 ("T6", 400, "C030"), ("T6", 400, "C030"), ("T7", 500, "C040"), ("T8", 1000, "C050")])
w("rejects.csv", ["key", "reason"], [("T3", "unmapped product code P99")])
w("adjustments.csv", ["cell", "amount", "user", "created", "comment", "status"], [
 ("C040", 120, "jdoe", "2026-12-02", "manual correction for T7", "approved")])
w("report.csv", ["cell", "value"], [("C010", 300), ("C020", 50), ("C030", 870), ("C040", 620), ("C050", 1000)])
