"""Run one model over one labelled document set, or summarise all finished runs.

    python scripts/evaluate_models.py run --set public --provider openai --model qwen2.5:7b
    python scripts/evaluate_models.py report

``run`` keeps its database in ``runs/`` and continues where it stopped. ``report`` writes ``results/evaluation.json`` and
``results/evaluation.md`` from the committed ``results/<set>_<model>_<prompt>.jsonl`` files.
"""

from __future__ import annotations

import argparse
import json
import re
import statistics
from pathlib import Path

from opsreportagent.config import load_settings
from opsreportagent.db import Database, Extraction
from opsreportagent.ingest import ingest_dir
from opsreportagent.llm import get_llm
from opsreportagent.pipeline import run_batch, unextracted_documents
from opsreportagent.scoring import GOLD_FIELDS, field_matches, load_gold

SETS = {
    "synthetic": ("data/corpus", "data/gold/gold_labels.csv"),
    "hard": ("data/hard/docs", "data/hard/gold_labels.csv"),
    "public": ("data/public/docs", "data/public/gold_labels.csv"),
}
RESULTS = Path("results")
REMOVED = rf"\b({'|'.join(GOLD_FIELDS)}) (.+?) is not in the document"


def run(args: argparse.Namespace) -> None:
    corpus, gold_path = SETS[args.set]
    gold = load_gold(gold_path)
    name = f"{args.set}_{re.sub(r'[^a-zA-Z0-9.]+', '-', args.model or args.provider)}_{args.prompt}"
    Path("runs").mkdir(exist_ok=True)
    RESULTS.mkdir(exist_ok=True)
    settings = load_settings(
        llm_provider=args.provider,
        model_name=args.model,
        prompt_version=args.prompt,
        database_url=f"sqlite:///runs/{name}.db",
    )
    llm = get_llm(settings)
    db = Database(settings.database_url)
    db.create_all()
    out = RESULTS / f"{name}.jsonl"
    with db.session() as session, out.open("a", encoding="utf-8") as fh:
        ingest_dir(corpus, session=session)
        session.commit()
        while todo := unextracted_documents(session, name):
            document, calls_before = todo[0], len(getattr(llm, "calls", []))
            run_batch(session, settings, name, prompt_version=args.prompt, limit=1, llm=llm)
            row = session.query(Extraction).filter_by(run_id=name, document_id=document.id).one()
            file = Path(document.source_path).name
            record = {
                "file": file,
                "model": settings.model,
                "prompt": args.prompt,
                "gold": {f: gold[file][f] or None for f in GOLD_FIELDS},
                "predicted": {f: getattr(row, f) for f in GOLD_FIELDS},
                "confidence": row.confidence,
                "needs_review": row.needs_review,
                "review_reason": row.review_reason,
                "summary": row.summary,
                "calls": getattr(llm, "calls", [])[calls_before:],
            }
            fh.write(json.dumps(record, ensure_ascii=False) + "\n")
            fh.flush()
            print(f"{file}: {len(todo) - 1} left, review: {row.review_reason}", flush=True)


def ratio(top: int, bottom: int) -> float | None:
    return round(top / bottom, 3) if bottom else None


def field_scores(rows: list[dict], field: str) -> dict:
    right = predicted = labelled = exact = 0
    for row in rows:
        guess, truth = row["predicted"][field], row["gold"][field]
        match = field_matches(field, guess, truth)
        exact += match
        predicted += guess is not None
        labelled += truth is not None
        right += match and guess is not None
    p, r = ratio(right, predicted), ratio(right, labelled)
    f1 = ratio(2 * right, predicted + labelled)
    return {"right": right, "predicted": predicted, "labelled": labelled, "precision": p, "recall": r, "f1": f1, "exact": exact}


def removed_values(rows: list[dict]) -> dict:
    """What the not-in-the-document check removed, and whether the label agrees that it was wrong."""
    wrong = correct = 0
    for row in rows:
        for field, value in re.findall(REMOVED, row["review_reason"] or ""):
            if field_matches(field, value.strip("'\""), row["gold"][field]):
                correct += 1
            else:
                wrong += 1
    return {"wrong_values_removed": wrong, "correct_values_removed": correct}


def summarise(rows: list[dict]) -> dict:
    bad = [any(not field_matches(f, r["predicted"][f], r["gold"][f]) for f in GOLD_FIELDS) for r in rows]
    flagged = [r["needs_review"] for r in rows]
    calls = [c for r in rows for c in r["calls"]]
    seconds = sorted(sum(c["seconds"] for c in r["calls"]) for r in rows)
    return {
        "documents": len(rows),
        "prompt": rows[0]["prompt"],
        "fields": {f: field_scores(rows, f) for f in GOLD_FIELDS},
        "all_fields_right": bad.count(False),
        "flagged": sum(flagged),
        "wrong_and_flagged": sum(b and f for b, f in zip(bad, flagged, strict=True)),
        "wrong_and_not_flagged": sum(b and not f for b, f in zip(bad, flagged, strict=True)),
        "rejected": sum((r["review_reason"] or "").startswith("rejected") for r in rows),
        "repair_calls": sum(c["repair"] for c in calls),
        "calls": len(calls),
        **removed_values(rows),
        "seconds_per_document": {
            "median": round(statistics.median(seconds), 2),
            "p95": round(seconds[min(len(seconds) - 1, round(0.95 * (len(seconds) - 1)))], 2),
        },
        "tokens_per_document": {
            kind: round(sum(c[f"{kind}_tokens"] for c in calls) / len(rows)) for kind in ("input", "output")
        },
    }


def report(_: argparse.Namespace) -> None:
    results: dict[str, dict] = {}
    for path in sorted(RESULTS.glob("*_*.jsonl")):
        rows = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]
        results.setdefault(path.stem.split("_", 1)[0], {})[f"{rows[0]['model']}, {rows[0]['prompt']}"] = summarise(rows)
    (RESULTS / "evaluation.json").write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")

    def cell(value: float | None) -> str:
        return "-" if value is None else f"{value:.2f}"

    lines = ["# Extraction results", "", "Written by `scripts/evaluate_models.py report`.", ""]
    for name, models in results.items():
        lines += [f"## {name}", "", "| Field | Labelled | " + " | ".join(f"{m} P / R / F1" for m in models) + " |"]
        lines.append("| --- | ---: |" + " --- |" * len(models))
        for field in GOLD_FIELDS:
            scores = [m["fields"][field] for m in models.values()]
            cells = [" / ".join(cell(s[k]) for k in ("precision", "recall", "f1")) for s in scores]
            lines.append(f"| {field} | {scores[0]['labelled']} | " + " | ".join(cells) + " |")
        lines += ["", "| | " + " | ".join(models) + " |", "| --- |" + " ---: |" * len(models)]
        for key in ("documents", "all_fields_right", "flagged", "wrong_and_flagged", "wrong_and_not_flagged", "rejected",
                    "calls", "repair_calls", "wrong_values_removed", "correct_values_removed"):  # fmt: skip
            lines.append(f"| {key.replace('_', ' ')} | " + " | ".join(str(m[key]) for m in models.values()) + " |")
        for key in ("seconds_per_document", "tokens_per_document"):
            parts = [", ".join(f"{k} {v}" for k, v in m[key].items()) for m in models.values()]
            lines.append(f"| {key.replace('_', ' ')} | " + " | ".join(parts) + " |")
        lines.append("")
    (RESULTS / "evaluation.md").write_text("\n".join(lines), encoding="utf-8")
    print("\n".join(lines))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = parser.add_subparsers(required=True)
    p = commands.add_parser("run")
    p.add_argument("--set", choices=SETS, required=True)
    p.add_argument("--provider", default="stub")
    p.add_argument("--model")
    p.add_argument("--prompt", default="v2")
    p.set_defaults(func=run)
    commands.add_parser("report").set_defaults(func=report)
    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
