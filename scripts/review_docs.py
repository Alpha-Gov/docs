"""Offline documentation review for Mintlify."""
import json
import re
from pathlib import Path

pages = [p for t in json.loads(Path("docs.json").read_text())["navigation"]["tabs"]
         for g in t["groups"] for p in g["pages"]]
assert len(set(pages)) == len(pages), "Repeated navigation entry"
tables = {}
for page in pages:
    body = Path(page + ".mdx").read_text()
    for target in re.findall(r"\]\((/[^)#? ]+)", body):
        assert target[1:] in pages or Path(target[1:]).is_file(), (page, target)
    assert not re.search(r"4,800|complimentary first year|rating-badge/", body, re.I), page
    rows = re.findall(r"^\| *\**(AAA|AA|A|BBB|BB|B|CCC|CC|C|D)\** *\|[^|]+\| *([0-9.-]+)", body, re.M)
    if rows:
        tables[page] = rows
assert set(tables) == {"methodology/rating-scale", "methodology/rubric"}, tables.keys()
scale = tables["methodology/rating-scale"]
assert len(scale) == 10 and scale == tables["methodology/rubric"], tables
print(len(pages), "pages reviewed")
