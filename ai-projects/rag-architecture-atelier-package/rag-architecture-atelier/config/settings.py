"""Central settings. Everything defaults to deterministic MOCK mode (no network, no credentials)."""
from dataclasses import dataclass
from pathlib import Path
import os

ROOT = Path(__file__).resolve().parent.parent

@dataclass(frozen=True)
class Settings:
    data_dir: Path = ROOT / "data"
    mode: str = os.environ.get("ATELIER_MODE", "mock")   # "mock" (default) or "real" (optional extension)
    chunk_size: int = 40          # words
    chunk_overlap: int = 8        # words
    top_k: int = 4
    embedding_dim: int = 256
    min_score: float = 0.15       # below this a chunk is treated as irrelevant
    max_iterations: int = 4       # agent loop budget
    max_tool_calls: int = 8

SETTINGS = Settings()
