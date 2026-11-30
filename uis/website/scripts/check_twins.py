"""Compare each Spanish page with its English twin: tags, ids, field names and option values (INV-03)."""
import sys
from html.parser import HTMLParser
from pathlib import Path

ANCHORS = {"inicio": "home", "servicios": "services", "talento": "talent", "contacto": "contact"}


class Structure(HTMLParser):
    def __init__(self):
        super().__init__()
        self.tags, self.ids, self.names, self.values = [], [], [], []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        self.tags.append(tag)
        if "id" in a:
            self.ids.append(a["id"])
        if "name" in a and tag in ("input", "select", "textarea"):
            self.names.append(a["name"])
        if tag == "option" or a.get("type") in ("radio", "checkbox"):
            self.values.append(a.get("value"))


def read(path):
    s = Structure()
    s.feed(Path(path).read_text(encoding="utf-8"))
    return s


def compare(es_path, en_path):
    es, en = read(es_path), read(en_path)
    problems = []
    if es.tags != en.tags:
        first = next(i for i, (a, b) in enumerate(zip(es.tags, en.tags)) if a != b) if len(es.tags) == len(en.tags) else min(len(es.tags), len(en.tags))
        problems.append(f"tags differ ({len(es.tags)} vs {len(en.tags)}), first at #{first}")
    expected_ids = [ANCHORS.get(i, i) for i in es.ids]
    if expected_ids != en.ids:
        problems.append(f"ids differ: {[(a, b) for a, b in zip(expected_ids, en.ids) if a != b]}")
    if es.names != en.names:
        problems.append(f"names differ: {es.names} vs {en.names}")
    if es.values != en.values:
        problems.append(f"values differ: {es.values} vs {en.values}")
    print(f"{es_path.name} <-> en/{en_path.name}: {len(es.tags)} tags, {len(es.ids)} ids, {len(es.names)} names, {len(es.values)} values -> "
          + ("OK" if not problems else "; ".join(problems)))
    return not problems


site = Path(__file__).resolve().parent.parent
ok = all([compare(site / "index.html", site / "en/index.html"),
          compare(site / "application.html", site / "en/application.html")])
sys.exit(0 if ok else 1)
