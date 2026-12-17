import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import pytest
from ingestion.pipeline import ingest

@pytest.fixture(scope="session")
def corpus():
    return ingest()

@pytest.fixture(scope="session")
def chunks(corpus):
    return corpus[1]
