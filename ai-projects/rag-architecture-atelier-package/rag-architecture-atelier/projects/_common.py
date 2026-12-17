import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

def show(ans, title=None):
    if title: print(f"\nQ: {title}")
    print("A:", ans.text); print("   cited:", ans.citations or "-", "| abstained:", ans.abstained)
