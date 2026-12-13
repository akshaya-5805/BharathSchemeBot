"""Lightweight local checks for the BharathSchemeBot API data and rules."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
data = json.loads((ROOT / "schemes.json").read_text(encoding="utf-8"))
assert isinstance(data, list) and len(data) == 24
assert all({"name", "category", "summary", "documents", "source"} <= set(item) for item in data)
assert all(item["source"].startswith("https://") for item in data)
print(f"PASS: {len(data)} scheme records loaded; required fields and HTTPS source strings present.")
print("NOTE: This checks file structure only, not the accuracy or current validity of scheme details.")
