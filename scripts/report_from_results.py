"""Write the weekly report from the committed answers of a model, without running the model again.

    python scripts/report_from_results.py --set public --model Qwen/Qwen2.5-7B-Instruct --prompt v3

It loads ``results/<set>_<model>_<prompt>.jsonl`` (written by ``evaluate_models.py run``) into a temporary database and
builds the report in ``reports/<model>/<set>/``. The fields, review flags and scores are the model's. The executive
summary is filled in from the totals by a template.
"""

from __future__ import annotations

import argparse
import json
import re
import tempfile
from pathlib import Path

from evaluate_models import RESULTS, SETS

from opsreportagent.config import load_settings
from opsreportagent.db import Document, Extraction, get_database
from opsreportagent.ingest import ingest_dir
from opsreportagent.report import build_report


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--set", choices=SETS, required=True)
    parser.add_argument("--model", required=True)
    parser.add_argument("--prompt", default="v3")
    parser.add_argument("--weeks", type=int, default=6)
    args = parser.parse_args()

    corpus, gold = SETS[args.set]
    slug = re.sub(r"[^a-zA-Z0-9.]+", "-", args.model)
    rows = [json.loads(line) for line in (RESULTS / f"{args.set}_{slug}_{args.prompt}.jsonl").read_text().splitlines()]
    run_id = f"{args.set}-{args.prompt}"
    out = Path("reports") / slug / args.set
    with tempfile.TemporaryDirectory() as folder:
        settings = load_settings(
            llm_provider="stub",
            database_url=f"sqlite:///{folder}/report.db",
            reports_dir=str(out),
            gold_dir=str(Path(gold).parent),
        )
        db = get_database(settings.database_url)
        db.create_all()
        with db.session_scope() as session:
            ingest_dir(corpus, session=session)
            session.flush()
            documents = {Path(d.source_path).name: d.id for d in session.query(Document)}
            for row in rows:
                session.add(
                    Extraction(
                        document_id=documents[row["file"]],
                        run_id=run_id,
                        prompt_version=row["prompt"],
                        model=row["model"],
                        **row["predicted"],
                        **{k: row[k] for k in ("confidence", "needs_review", "review_reason", "summary")},
                    )
                )
        print(build_report(run_id, weeks=args.weeks, settings=settings).md_path)


if __name__ == "__main__":
    main()
