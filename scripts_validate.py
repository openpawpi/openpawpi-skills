"""Validate registry.json schema, unique IDs, SemVer, and allowed permissions."""
import json, re, sys
from pathlib import Path

ALLOWED_PERMS = {"voice", "motion", "audio", "memory", "network"}
ID_RE = re.compile(r"^[a-z0-9_]{1,48}$")
SEMVER_RE = re.compile(r"^\d+\.\d+\.\d+$")

data = json.loads(Path("registry.json").read_text(encoding="utf-8"))
assert data.get("schema_version") == 1, "schema_version must be 1"
skills = data.get("skills")
assert isinstance(skills, list) and skills, "skills must be a non-empty list"

seen = set()
for s in skills:
    sid = s["id"]
    assert ID_RE.fullmatch(sid), f"Invalid skill id: {sid}"
    assert sid not in seen, f"Duplicate skill id: {sid}"
    seen.add(sid)
    assert SEMVER_RE.fullmatch(s["version"]), f"Invalid SemVer for {sid}: {s['version']}"
    assert s["repo"].startswith("https://"), f"Repo must be HTTPS for {sid}"
    for p in s.get("permissions", []):
        assert p in ALLOWED_PERMS, f"Invalid permission '{p}' for {sid}"

print(f"OK: validated {len(skills)} skills in registry.json")
