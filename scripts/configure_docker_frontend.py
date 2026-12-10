"""Make the API base configurable without replacing frontend components."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OLD = "const API = 'http://127.0.0.1:8000'"
NEW = "const API = import.meta.env.VITE_API_BASE_URL ?? 'http://127.0.0.1:8000'"
paths = [ROOT / "frontend/src/App.tsx", ROOT / "frontend/src/AdvancedPages.tsx"]
changes = []
for path in paths:
    original = path.read_bytes()
    if NEW.encode() in original:
        print(f"Already configured: {path.name}")
        continue
    if original.count(OLD.encode()) != 1:
        raise SystemExit(f"Unexpected API configuration in {path}; no files changed. Inspect manually.")
    changes.append((path, original.replace(OLD.encode(), NEW.encode(), 1)))
for path, updated in changes:
    path.write_bytes(updated)
    print(f"Updated: {path.name}")
print("Frontend API configuration ready.")
