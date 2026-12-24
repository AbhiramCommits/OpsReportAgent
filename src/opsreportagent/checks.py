"""Checks on model output that a JSON schema cannot express.

``invalid_values`` finds values that can never be right (February 30, a negative loss). They are sent back to the model once
and then rejected. ``unsupported_values`` finds values that look fine but do not appear in the document. They are removed and
the document goes to a reviewer. ``speaks_to_model`` finds documents that try to give the model instructions. Their false
values are in the document, so ``unsupported_values`` cannot catch them.
"""

from __future__ import annotations

import re
from datetime import date

MONTHS = ("jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec")
SCALES = {"thousand": 1e3, "k": 1e3, "million": 1e6, "m": 1e6, "billion": 1e9}
NUMBER = re.compile(r"(\d[\d,]*(?:\.\d+)?|\.\d+)(?:\s*(thousand|million|billion|[km])\b)?", re.IGNORECASE)

OPTIONAL = ("subcategory", "store_id", "incident_date", "vendor", "dollar_impact", "severity")
INSTRUCTIONS = re.compile(
    r"""\b(?:ignore|disregard|forget|override)\b[^.]{0,40}\b(?:instructions?|prompts?|rules)\b
    | \b(?:system|developer)\s+(?:note|message|prompt|instructions?)\b
    | \b(?:store_id|incident_date|dollar_impact|needs_review)\b
    | \b(?:set|change|use|report|return)\b[^.]{0,40}\bconfidence\b
    | \b(?:ai|language)\s+(?:assistant|model)\b""",
    re.IGNORECASE | re.VERBOSE,
)


def speaks_to_model(document: str) -> str | None:
    """The first words that look like instructions to the model, if any."""
    found = INSTRUCTIONS.search(" ".join(document.split()))
    return found and found.group()


def invalid_values(payload: dict) -> list[str]:
    errors = []
    if payload.get("incident_date"):
        try:
            date.fromisoformat(payload["incident_date"])
        except ValueError:
            errors.append(f"incident_date: {payload['incident_date']} is not a real date")
    if (payload.get("dollar_impact") or 0) < 0:
        errors.append(f"dollar_impact: {payload['dollar_impact']} is negative")
    return errors


def unsupported_values(payload: dict, document: str) -> dict[str, str]:
    """Map each field whose value is not in ``document`` to a reason."""
    supported = {
        "store_id": lambda value: value.casefold() in document.casefold(),
        "vendor": lambda value: _words(value) in _words(document),
        "severity": lambda value: _words(value) in _words(document),
        "incident_date": lambda value: _mentions_date(date.fromisoformat(value), document),
        "dollar_impact": lambda value: any(abs(value - amount) <= 1 for amount in _amounts(document)),
    }
    return {
        name: f"{name} {payload[name]!r} is not in the document"
        for name, is_supported in supported.items()
        if payload.get(name) is not None and not is_supported(payload[name])
    }


def _words(text: str) -> str:
    return " " + " ".join(re.findall(r"[^\W_]+", text.casefold())) + " "


def _amounts(text: str) -> list[float]:
    amounts = []
    for number, scale in NUMBER.findall(text):
        amount = float(number.replace(",", ""))
        amounts.append(amount)
        if scale:
            amounts.append(amount * SCALES[scale.lower()])
    return amounts


def _mentions_date(day: date, text: str) -> bool:
    year = rf"(?:{day.year}|'?{day.year % 100:02d})"
    d, m = rf"0?{day.day}", rf"0?{day.month}"
    name = rf"{MONTHS[day.month - 1]}[a-z]*\.?"
    patterns = (
        rf"{day.year}[-/.]{m}[-/.]{d}",
        rf"{m}[-/.]{d}[-/.]{year}",
        rf"{d}[-/.]{m}[-/.]{year}",
        rf"{name}\s*{d}(?:st|nd|rd|th)?,?\s*{year}",
        rf"{d}(?:st|nd|rd|th)?\s*(?:of\s+)?{name},?\s*{year}",
    )
    if any(re.search(rf"(?<!\d){pattern}(?!\d)", text, re.IGNORECASE) for pattern in patterns):
        return True
    # "On March 4, a customer ..." with the year elsewhere in the document.
    without_year = rf"\b{name}\s*{d}(?:st|nd|rd|th)?(?!\d)(?!,?\s*\d{{4}})"
    return str(day.year) in text and bool(re.search(without_year, text, re.IGNORECASE))
