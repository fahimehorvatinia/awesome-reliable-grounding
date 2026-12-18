"""Build the repository index with Python 3.9+ and the standard library.

Run python3 scripts/build_readme.py, or add --check to compare without writing.
The adjacent readme_catalog.json stores display names, group order, and the
separate survey bibliography. Paper metadata and counts come from data/.
"""
import argparse
import csv
import html
import json
import re
from collections import Counter, defaultdict
from pathlib import Path
from urllib.parse import quote

HERE = Path(__file__).resolve().parent
FAMILIES = [
    ("🖼️", "Image"), ("🎬", "Video"), ("🔊", "Audio and audio-visual"),
    ("🧊", "3D and spatial"), ("🛰️", "Other sensors and domains"),
    ("📎", "Cross-cutting analyses"),
]
ROLES = {"method": "Methods", "dataset": "Datasets and benchmarks",
         "analysis": "Analyses and audits", "supporting": "Supporting works"}
SINGULAR = {"method": "Method", "dataset": "Dataset or benchmark",
            "analysis": "Analysis or audit", "supporting": "Supporting work"}
TYPES = {
    "E1": "Proposal and ranking", "E2": "Dense fusion", "E3": "Query-based set prediction",
    "E4": "Open-set pretraining", "E5": "Promptable segmenter and adapter",
    "E6": "Coordinates as text", "E7": "Mask token", "E8": "Agentic or RL reasoning",
    "E9": "Training-free composition",
}
CONDITIONS = {
    "absent target/false premise": "Absent target / false premise",
    "ambiguity/distractors": "Ambiguity / distractors", "multi-target": "Multiple targets",
    "novel categories/compositions": "Novel categories / compositions",
    "domain/sensor shift": "Domain / sensor shift", "missing modality": "Missing modality",
    "degraded/noisy modality": "Degraded / noisy modality", "conflicting modalities": "Conflicting modalities",
    "long-horizon drift": "Long-horizon drift", "adversarial": "Adversarial",
}
MECHANISMS = {
    "existence/abstention head": "Existence / abstention head",
    "confidence/uncertainty": "Confidence / uncertainty",
    "cycle/reg consistency": "Cycle / REG consistency",
    "temporal/cross-view consistency": "Temporal / cross-view consistency",
    "self-verification/re-grounding": "Self-verification / re-grounding",
    "external verifier": "External verifier", "traceable evidence": "Traceable evidence",
    "interactive clarification": "Interactive clarification",
}
CHECKS = {"cycle/reg consistency", "temporal/cross-view consistency",
          "self-verification/re-grounding", "external verifier"}
PUBLIC_URL = "https://github.com/fahimehorvatinia/awesome-reliable-grounding"
ORIGINAL = PUBLIC_URL + "/tree/2ba9baef0a0e1e3f23e0556ec4ceeab038b63eff"


def cell(value):
    text = " ".join(str(value).replace("$^3$", "³").split())
    return re.sub(r"([|\[\]*])", r"\\\1", html.escape(text, quote=False))


def url(value):
    if not re.fullmatch(r"https?://[^\s]+", value):
        raise ValueError(f"Invalid URL: {value!r}")
    return quote(value, safe=":/?&=+%#@;,-_.~!")


def link(record, label=None):
    target = "https://doi.org/" + record["doi"] if record.get("doi") else record["url"]
    return f"[{cell(label or record['title'])}]({url(target)})"


def code(record):
    resource = record.get("code_url", "").strip()
    if not resource:
        return "—"
    address = resource.split()[0]
    label = "project" if "project" in resource[len(address):].lower() else "code"
    return f"[{label}]({url(address)})"


def tag(record):
    return {"preprint": " ⚠️", "workshop": " (W)", "peer-reviewed": ""}[record["status"]]


def tags(record, field):
    return {item.casefold() for item in record[field]}


def role(record):
    value = record["E_paradigm"].split()[0]
    if value in TYPES:
        return "method"
    if value not in ROLES or value == "method":
        raise ValueError(f"Unknown E value for {record['key']}: {value}")
    return value


def family(record):
    a, b = tags(record, "A_query"), tags(record, "B_target")
    if b & {"point cloud", "rgb-d", "radiance field/3dgs"}:
        return "3D and spatial"
    if b & {"audio-visual video", "audio-only"} or "non-speech sound" in a:
        return "Audio and audio-visual"
    if b & {"remote sensing", "medical", "lidar/radar/thermal"}:
        return "Other sensors and domains"
    if "silent video" in b:
        return "Video"
    if "image" in b:
        return "Image"
    if b or role(record) != "analysis":
        raise ValueError(f"Unrecognised browsing family for {record['key']}")
    return "Cross-cutting analyses"


def read_csv(path):
    with path.open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def anchor(name):
    return name.lower().replace(" ", "-")


def build(root):
    data = root / "data"
    catalog = json.loads((HERE / "readme_catalog.json").read_text(encoding="utf-8"))
    surveys, benchmarks = catalog["surveys"], catalog["benchmarks"]
    records = [json.loads(line) for line in (data / "literature_db.jsonl").read_text(
        encoding="utf-8").splitlines() if line.strip()]
    records.sort(key=lambda r: (-int(r["year"]), r["title"].casefold(), r["key"]))
    db = {r["key"]: r for r in records}
    if len(db) != len(records) or len({s["url"] for s in surveys}) != len(surveys):
        raise ValueError("Repeated paper key or survey URL")
    for field, vocab, default in [("G_conditions", CONDITIONS, "nominal"),
                                  ("H_verification", MECHANISMS, "none")]:
        for r in records:
            values = tags(r, field)
            if not values or (values != {default} and not values <= vocab.keys()):
                raise ValueError(f"Invalid {field} for {r['key']}: {values}")
    results = read_csv(data / "benchmark_values.csv")
    rates = read_csv(data / "explicit_decision_rates.csv")
    for item in results + rates:
        if item["key"] not in db:
            raise ValueError(f"Unknown source: {item['key']}")
    scenarios = {r["scope"]: r for r in read_csv(data / "method_sensitivity.csv")}
    history, current = scenarios["historical"], scenarios["revised"]
    n, n_bench = len(records), sum(map(len, benchmarks.values()))
    statuses = Counter(r["status"] for r in records)
    roles = Counter(role(r) for r in records)
    methods = [r for r in records if role(r) == "method"]
    hh = [tags(r, "H_verification") for r in methods]
    none = hh.count({"none"})
    trace = hh.count({"traceable evidence"})
    check = sum(bool(s & CHECKS) for s in hh)
    if (len(hh), none, trace, check) != tuple(int(current[k]) for k in (
            "method_n", "H_none", "trace_only", "any_explicit_check")):
        raise ValueError("Rebuild the data tables before regenerating the index")
    by_family = defaultdict(list)
    for r in records:
        by_family[family(r)].append(r)
    out = []

    def section(identifier, title):
        out.extend([f'<a id="{identifier}"></a>', "", f"## {title}", ""])

    def detail(title, rows, mode):
        opening = " open" if mode == "dataset" else ""
        out.extend([f"<details{opening}><summary><b>{title}</b> ({len(rows)})</summary>", ""])
        columns = ["Paper", "Venue"]
        if mode == "method":
            columns.append("Type")
        if mode == "index":
            columns.append("Role")
        else:
            columns.append("Code or project")
        out.extend(["| " + " | ".join(columns) + " |", "|" + "---|" * len(columns)])
        for r in rows:
            values = [link(r), cell(r["venue"]) + tag(r)]
            if mode == "method":
                typ = r["E_paradigm"].split()[0]
                values.append(f"{typ} · {TYPES[typ]}")
            if mode == "index":
                values.append(SINGULAR[role(r)])
            else:
                values.append(code(r))
            out.append("| " + " | ".join(values) + " |")
        out.extend(["", "</details>", ""])

    def facet(field, names, default, default_label):
        groups = []
        out.extend(["| Label | All records | Methods | Recent peer-reviewed examples |",
                    "|---|---:|---:|---|"])
        for value, name in [*names.items(), (default, default_label)]:
            rows = [r for r in records if value in tags(r, field)]
            examples = [link(r) for r in rows if r["status"] == "peer-reviewed"][:2]
            count = sum(role(r) == "method" for r in rows)
            out.append(f"| {name} | {len(rows)} | {count} | {' · '.join(examples) or '—'} |")
            if value != default:
                groups.append((name, rows))
        out.append("")
        for name, rows in groups:
            detail(name, rows, "index")

    out.extend([
        '<div align="center">', "", "# 🎯 Awesome Reliable Multimodal Grounding", "",
        "**A curated guide to grounding methods, benchmarks and reliability evidence.**", "",
        f"![papers](https://img.shields.io/badge/papers-{n}-blue) "
        f"![surveys](https://img.shields.io/badge/surveys-{len(surveys)}-blueviolet) "
        f"![benchmark values](https://img.shields.io/badge/benchmark%20values-{len(results)}-orange) "
        "![license](https://img.shields.io/badge/license-CC%20BY%204.0-lightgrey)", "",
        "</div>", "",
        "A grounding system can locate a person described in a sentence, mark the object making a sound or find the moment an event occurs in a video. What happens when the sound is missing, two cues disagree or the requested person never appears? Browse the evidence by [condition](#reliability-conditions), [output check](#verification-mechanisms) or [benchmark](#benchmarks).", "",
        "Companion repository for *Reliable Multimodal Grounding: A Survey* by Fahimeh Orvati Nia.", "",
        "## 📌 At a glance", "", "| Collection | Coverage |", "|---|---|",
        f"| Primary records | **{n}** · {statuses['peer-reviewed']} peer-reviewed · {statuses['preprint']} preprints ⚠️ · {statuses['workshop']} workshop papers (W) |",
        f"| Roles | **{len(methods)} methods** · {roles['dataset']} datasets or benchmarks · {roles['analysis']} analyses or audits · {roles['supporting']} supporting works |",
        f"| Additional reading | **{len(surveys)} surveys** outside the primary records |",
        f"| Code or project links | **{sum(bool(r.get('code_url')) for r in records)}** records |",
        f"| Benchmark index | **{n_bench}** curated entries |",
        f"| Extracted results | **{len(results):,}** values from {len({r['key'] for r in results})} works |",
        f"| Methods with no recorded check or evidence mechanism in facet H | **{none} of {len(methods)}** ({100 * none / len(methods):.1f}%) |", "",
        f"The primary search closed on **17 November 2026**. The [original release]({ORIGINAL}) counted {history['method_n']} methods. The [current codebook](data/codebook.md) keeps the same {n} records and places {int(history['method_n']) - len(methods)} contextual works in a separate supporting role. [Publication metadata](data/corrections/revision_changes.jsonl) reflects subsequent corrections. [Supplementary searches](search/) are separate from these counts.", "",
        "## 🗂️ Contents", "", "| Browse papers | Reliability | Resources |", "|---|---|---|",
    ])
    reliability = ["[Reliability conditions](#reliability-conditions)", "[Checks and evidence](#verification-mechanisms)",
                   "[Benchmarks](#benchmarks)", "[Diagnostic](diagnostic/)"]
    resources = ["[Surveys](#surveys)", "[Taxonomy](#taxonomy)", "[Data and scripts](#data-and-scripts)",
                 "[Citation](#citation)", "[Search records](search/)"]
    for i, (emoji, name) in enumerate(FAMILIES):
        out.append(f"| [{emoji} {name}](#{anchor(name)}) | {reliability[i] if i < len(reliability) else ''} | {resources[i] if i < len(resources) else ''} |")
    out.append("")
    section("taxonomy", "🧭 Taxonomy")
    out.extend([
        "Each record has one role or method type in facet E. The other facets allow multiple labels. The [codebook](data/codebook.md) defines admission rules, borderline cases and each label.", "",
        "| Facet | Question | Examples |", "|---|---|---|",
        "| **A** Query | How is the referent specified? | Expression, speech, sound, exemplar, gesture |",
        "| **B** Target | Where is the referent sought? | Image, video, audio, point cloud, RGB-D, medical image |",
        "| **C** Referent | What is sought? | Object, part, region, set, event, sound source |",
        "| **D** Output | What location is returned? | Point, box, mask, interval, track, indexed text |",
        "| **E** Method or role | What does the work contribute? | E1–E9 method, dataset, analysis, supporting work |",
        "| **F** Supervision | How is the system trained? | Full, weak, self-supervised, synthetic, reward-based |",
        "| **G** Condition | What challenge does the work address? | Missing input, ambiguity, absence, shift, drift |",
        "| **H** Checks and evidence | What supports or checks the prediction? | Abstention, uncertainty, consistency, evidence, clarification |", "",
        "For browsing, each work appears once below. A work covering several families is listed under the first match in this order — 3D, audio, other sensors, video, image. Analyses without a target modality appear separately. The [method-family counts](data/method_families.csv) allow overlap.", "",
    ])
    for emoji, name in FAMILIES:
        rows = by_family[name]
        section(anchor(name), f"{emoji} {name}")
        counts = Counter(role(r) for r in rows)
        out.extend([f"**{len(rows)} records** · " + " · ".join(
            f"{counts[k]} {(SINGULAR[k] if counts[k] == 1 else v).lower()}"
            for k, v in ROLES.items() if counts[k]), ""])
        for kind in ("dataset", "method", "analysis", "supporting"):
            if counts[kind]:
                detail(ROLES[kind], [r for r in rows if role(r) == kind], kind)

    section("reliability-conditions", "⚖️ Reliability conditions")
    out.extend([
        "Facet G records challenges addressed by a work. A label alone cannot establish that the work measured localisation under that condition. Labels may overlap. Nominal denotes no specific challenge coded. The [alternative full-text coding](data/fulltext_audit/G_sensitivity.csv) is reported separately.", "",
    ])
    facet("G_conditions", CONDITIONS, "nominal", "Nominal only")
    section("verification-mechanisms", "✔️ Output checks and evidence")
    out.extend([
        f"Facet H covers distinct forms of support. Of {len(methods)} methods, **{none}** have no coded mechanism and **{len(methods) - none}** have at least one. Among the latter, **{trace}** expose traceable evidence alone. **{check}** use at least one explicit check from the cycle, temporal or cross-view, self-verification and external-verifier categories.", "",
        "An uncertainty estimate alone gives no guarantee of calibration. The [event register](data/calibration_events.csv) distinguishes the events and scores that were actually assessed. The coding and repeat checks were AI-assisted. [Agreement results](data/agreement_summary.csv) quantify reproducibility across passes. Independent human agreement remains unmeasured.", "",
    ])
    facet("H_verification", MECHANISMS, "none", "None recorded")
    section("benchmarks", "🧪 Benchmarks")
    out.extend([
        "Each link points to the introducing work. Output and condition labels describe that work as a whole. A particular benchmark split may test only some of them. Check the original protocol before attributing a stress test to a benchmark.", "",
        "| Benchmark | Family | Outputs in paper | Conditions in paper |", "|---|---|---|---|",
    ])
    for name, items in benchmarks.items():
        for item in items:
            r = db[item["key"]]
            labels = [label for value, label in CONDITIONS.items() if value in tags(r, "G_conditions")]
            out.append(f"| {link(r, item['name'])}{tag(r)} | {cell(name)} | {cell(', '.join(r['D_output'])) or '—'} | {', '.join(labels) or 'Nominal only'} |")
    out.append("")
    section("surveys", "📖 Surveys")
    out.extend(["| Survey | Venue | Year |", "|---|---|---:|"])
    out.extend(f"| {link(s)} | {cell(s['venue'])} | {s['year']} |" for s in surveys)
    out.append("")
    section("data-and-scripts", "📦 Data and scripts")
    out.extend([
        "| Resource | Contents |", "|---|---|",
        "| [Records in CSV](data/literature_db.csv) · [JSONL](data/literature_db.jsonl) · [BibTeX](data/references.bib) | Facets, models, datasets, metrics, limitations, source links and references |",
        "| [Codebook](data/codebook.md) · [Corrections](data/corrections/) · [Counts](data/facet_counts.csv) | Current definitions, decisions and label totals |",
        f"| [Benchmark values](data/benchmark_values.csv) · [Decision rates](data/explicit_decision_rates.csv) | Source tables and settings, including a narrow subset of {len(rates)} explicit decision rates from {len({r['key'] for r in rates})} works |",
        "| [Search records](search/) · [Historical gap searches](data/gap_search/) | Queries, candidate records and scope decisions |",
        "| [Original coding exercise](data/icr/) · [Full-text audit](data/fulltext_audit/) · [Agreement](data/agreement_by_label.csv) | AI-assisted checks by label and source |",
        "| [Method sensitivity](data/method_sensitivity.csv) · [Scope](data/H_by_scope.csv) | Effects of the revised eligibility and mechanism rules |",
        "| [Bibliometrics](data/bibliometrics/) · [Timeline](data/timeline.csv) | Historical search counts and selected milestones |",
        "| [Diagnostic](diagnostic/) | Separate diagnostic exercise and reproduction files |",
        "| [Data rebuild](data/rebuild.py) · [Scripts](scripts/) · [Index catalog](scripts/readme_catalog.json) | Rebuild the coding tables and regenerate this index |", "",
        "Compare results only when the benchmark version, split, metric, supervision, training data and evaluation protocol match.", "",
        "To reproduce the index from the repository root, run these commands with Python 3.9 or later. These commands use the standard library and work offline. For the [complete offline checks](scripts/README.md), including the paired evaluation, install NumPy and run `python3 -B scripts/verify_release.py`.", "",
        "```sh", "python3 -B data/rebuild.py", "python3 -B scripts/build_readme.py", "python3 -B scripts/build_readme.py --check", "```", "",
        "## 🤝 Contributing", "",
        "Open an issue or pull request with the title, venue, official source and any relevant table or section. For corrections, include the affected record and the evidence for the change.", "",
    ])
    section("citation", "📝 Citation")
    out.extend([
        "The survey is a manuscript in preparation. Use the following provisional citation until publication.", "",
        "```bibtex", "@misc{orvatinia2026reliable,", "  title  = {Reliable Multimodal Grounding: A Survey},",
        "  author = {Orvati Nia, Fahimeh},", "  year   = {2026},", "  note   = {In preparation},",
        "  url    = {" + PUBLIC_URL + "}", "}", "```", "",
    ])
    out.extend([
        f"Please cite [Awesome Reliable Multimodal Grounding]({PUBLIC_URL}) with the commit identifier and access date for the version you used. Cite the original papers when using their methods, datasets or results.", "",
        "## 📄 License", "", "List and data under [CC BY 4.0](LICENSE) · Scripts under [MIT](scripts/LICENSE)", "",
    ])
    return "\n".join(out)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=HERE.parent, help="repository root")
    parser.add_argument("--output", type=Path, help="default is README.md at the repository root")
    parser.add_argument("--check", action="store_true", help="verify the generated file without writing")
    args = parser.parse_args()
    output = args.output or args.root / "README.md"
    expected = build(args.root).encode("utf-8")
    if args.check:
        if not output.exists() or output.read_bytes() != expected:
            raise SystemExit(f"Index missing or out of date: {output}")
        print(f"Index is current: {output}")
    else:
        output.write_bytes(expected)
        print(f"Wrote {output}")


if __name__ == "__main__":
    main()
