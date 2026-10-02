import json
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data" / "tides-2026-12.json"
TABLE = json.loads(DATA.read_text(encoding="utf-8"))


def tides_for(day):
    """High and low water for a date like 2026-12-14, or None if the table doesn't cover it."""
    return TABLE.get(day)
