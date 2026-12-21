"""Validate the mapped technique catalog with the Python standard library."""
import json
import re
from pathlib import Path
from collections import Counter

ROOT = Path(__file__).resolve().parents[1]
manifest = json.loads((ROOT / "manifest.json").read_text())
skills = manifest["skills"]
assert len(skills) == 81, len(skills)
assert len({s["name"] for s in skills}) == 81, "Duplicate name"
assert len({s["source"] for s in skills}) == 81, "Duplicate source"
assert len({s["category"] for s in skills}) == 9, "Unexpected category count"
expected = {s["path"] for s in skills}
actual = {str(p.relative_to(ROOT)) for p in (ROOT / ".agents/skills").glob("*/SKILL.md")}
assert actual == expected, (expected - actual, actual - expected)
for skill in skills:
    p = ROOT / skill["path"]
    content = p.read_text()
    match = re.match(r"^---\nname: ([a-z0-9-]+)\ndescription: (.+)\n---\n", content)
    assert match and match[1] == skill["name"], p
    assert len(match[1]) <= 64 and match[1] == p.parent.name, p
    assert json.loads(match[2]).strip(), p
    for section in ["## Procedure", "## Example", "## Acceptance check", "## Source"]:
        assert section in content, (p, section)
    assert skill["source"] in content, p
    assert (ROOT / "README.md").read_text().find(skill["path"]) >= 0, p
for category, count in Counter(s["category"] for s in skills).items():
    print(f"{category}: {count}")
print("Validated all 81 skills, source links, paths and metadata.")
