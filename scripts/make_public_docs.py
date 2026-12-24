"""Turn data/public/sources.json into the documents and gold labels of the realistic set.

The texts are US government records (OSHA, FDA, Department of Justice) and in the public domain. The words are theirs; the
file formats are mine. Defendants' names were removed.
"""

from __future__ import annotations

import csv
import email.utils
import json
from email.message import EmailMessage
from pathlib import Path
from xml.sax.saxutils import escape

import docx
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import Paragraph, SimpleDocTemplate

ROOT = Path(__file__).resolve().parent.parent / "data" / "public"
FIELDS = ("category", "store_id", "incident_date", "vendor", "dollar_impact", "severity")


def write_docx(path: Path, source: dict) -> None:
    document = docx.Document()
    document.add_heading(source["title"])
    for line in source["lines"]:
        document.add_paragraph(line)
    document.save(str(path))


def write_pdf(path: Path, source: dict) -> None:
    styles = getSampleStyleSheet()
    story = [Paragraph(escape(source["title"]), styles["Heading1"])]
    story += [Paragraph(escape(line), styles["BodyText"]) for line in source["lines"]]
    SimpleDocTemplate(str(path), invariant=1).build(story)


def write_eml(path: Path, source: dict) -> None:
    message = EmailMessage()
    message["From"] = "newsroom@agency.example"
    message["To"] = "store-ops@retailco.example"
    message["Subject"] = source["title"]
    message["Date"] = email.utils.formatdate(source["sent"])
    message.set_content(f"<html><body>{source['html']}</body></html>", subtype="html")
    path.write_bytes(message.as_bytes())


def main() -> None:
    sources = json.loads((ROOT / "sources.json").read_text(encoding="utf-8"))
    documents = ROOT / "docs"
    documents.mkdir(exist_ok=True)
    writers = {".docx": write_docx, ".pdf": write_pdf, ".eml": write_eml}
    for source in sources:
        path = documents / source["file"]
        writers[path.suffix](path, source)
    with (ROOT / "gold_labels.csv").open("w", newline="", encoding="utf-8") as fh:
        writer = csv.writer(fh)
        writer.writerow(["source_file", *FIELDS])
        writer.writerows([s["file"], *(s["gold"].get(f) for f in FIELDS)] for s in sources)
    print(f"wrote {len(sources)} documents to {documents}")


if __name__ == "__main__":
    main()
