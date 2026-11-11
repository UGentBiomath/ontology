# /// script
# dependencies = ["rdflib>=7"]
# ///
"""One key per input over the files its owl:imports closure reads.

    closure_key.py <catalog-v001.xml> <extra-file>... -- <input.ttl>...

Prints ``<key> <input>`` per input. The key hashes the extra files (the
catalog, the calling script) and the content of every file in the input's
import closure, imports resolved through the catalog as ROBOT resolves them.
An import the catalog does not map is hashed by its IRI, so adding a mapping
for it changes the key. validate.sh keys each HermiT verdict on this, so an
edit re-runs only the closures that read the edited file.
"""
from __future__ import annotations

import hashlib
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

from rdflib import OWL, Graph


def catalog(path: Path) -> dict[str, Path]:
    return {el.get("name"): (path.parent / el.get("uri")).resolve()
            for el in ET.parse(path).iter() if el.tag.endswith("uri")}


def closure(start: Path, mapped: dict[str, Path], imports: dict) -> tuple[set, set]:
    """The files ``start`` reads, and the IRIs it imports that nothing maps."""
    files, unmapped, todo = set(), set(), [start.resolve()]
    while todo:
        f = todo.pop()
        if f in files:
            continue
        files.add(f)
        if f not in imports:
            g = Graph().parse(f, format="turtle" if f.suffix == ".ttl" else None)
            imports[f] = {str(o) for o in g.objects(None, OWL.imports)}
        for iri in imports[f]:
            if iri in mapped:
                todo.append(mapped[iri])
            else:
                unmapped.add(iri)
    return files, unmapped


def main(argv: list[str]) -> None:
    sep = argv.index("--")
    cat, extras, inputs = Path(argv[0]), argv[0:sep], argv[sep + 1:]
    mapped, imports = catalog(cat), {}
    base = hashlib.sha256()
    for e in extras:
        base.update(Path(e).read_bytes())
    for i in inputs:
        files, unmapped = closure(Path(i), mapped, imports)
        h = base.copy()
        for f in sorted(files):
            h.update(str(f).encode() + b"\0" + f.read_bytes())
        for iri in sorted(unmapped):
            h.update(iri.encode())
        print(h.hexdigest()[:16], i)


if __name__ == "__main__":
    main(sys.argv[1:])
