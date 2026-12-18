"""Check the public survey release offline without modifying the working tree."""
import csv
import json
import re
import shutil
import subprocess
import sys
import tempfile
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def run(directory, script, *args):
    subprocess.run([sys.executable, "-B", script, *args], cwd=directory, check=True)


def read_rows(name):
    with (ROOT / name).open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def check_records():
    records = [json.loads(line) for line in (ROOT / "data/literature_db.jsonl")
               .read_text(encoding="utf-8").splitlines()]
    flat = read_rows("data/literature_db.csv")
    by_key = {r["key"]: r for r in records}
    assert len(records) == len(flat) == len(by_key) == 373
    assert {x["key"] for x in flat} == set(by_key)
    for row in flat:
        for field, value in row.items():
            source = by_key[row["key"]][field]
            expected = "; ".join(source) if isinstance(source, list) else str(source or "")
            assert value == expected, (row["key"], field)
    methods = [r for r in records if re.match(r"^E[1-9](?: |$)", r["E_paradigm"])]
    assert len(methods) == 274 and all(r["D_output"] for r in methods)
    assert sum(r["H_verification"] == ["none"] for r in methods) == 213
    assert sum(r["E_paradigm"] == "supporting" for r in records) == 10
    counts = {(r["facet"], r["value"]): int(r["count"]) for r in read_rows("data/facet_counts.csv")}
    for facet, default, n in [("G_conditions", "nominal", 121), ("H_verification", "none", 286)]:
        tallies = Counter()
        for paper in records:
            labels = paper[facet]
            assert labels and len(labels) == len(set(labels))
            assert default not in labels or labels == [default], paper["key"]
            tallies.update(label.lower() for label in labels)
        assert tallies[default] == n
        assert dict(tallies) == {v: c for (f, v), c in counts.items() if f == facet}
    assert by_key["zhang2023multi3drefer"]["H_verification"] == ["existence/abstention head"]
    assert by_key["julin2026anchor"]["G_conditions"] == ["missing modality"]
    assert len(read_rows("data/benchmark_values.csv")) == 1109
    assert len(read_rows("search/original_queries.csv")) == 402
    print("CSV and JSONL agree on every exported field. Verified 213/274, 121 nominal and 286 none.")


def check_rebuild():
    with tempfile.TemporaryDirectory() as temp:
        copy = Path(temp)
        for name in ("data", "diagnostic"):
            shutil.copytree(ROOT / name, copy / name, ignore=shutil.ignore_patterns("__pycache__"))
        run(copy, "data/rebuild.py")
        run(copy, "diagnostic/summarise.py")
        for name in ("data", "diagnostic"):
            for f in (copy / name).rglob("*"):
                if f.is_file() and f.suffix in (".jsonl", ".csv", ".tsv"):
                    original = ROOT / f.relative_to(copy)
                    assert f.read_text(encoding="utf-8") == original.read_text(encoding="utf-8"), f.name


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so all verification checks are active.")
    check_records()
    check_rebuild()
    run(ROOT, "search/reproduce.py")
    run(ROOT, "scripts/build_readme.py", "--check")
    print("All offline checks passed.")
