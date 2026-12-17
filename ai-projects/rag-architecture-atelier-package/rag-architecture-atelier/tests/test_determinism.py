"""Outputs must not depend on PYTHONHASHSEED (set iteration order)."""
import os, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def test_projects_deterministic_across_hash_seeds():
    for proj in ("P02_graphrag_explorer", "P03_agentic_research", "P04_hybrid_retrieval"):
        outs = set()
        for seed in ("1", "2", "3"):
            env = dict(os.environ, PYTHONHASHSEED=seed)
            r = subprocess.run([sys.executable, str(ROOT / "projects" / proj / "run.py")], capture_output=True, text=True, env=env, cwd=ROOT)
            assert r.returncode == 0, r.stderr
            outs.add(r.stdout)
        assert len(outs) == 1, proj
