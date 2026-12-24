# Extraction results

Written by `scripts/evaluate_models.py report`.

## hard

| Field | Labelled | stub-deterministic-v1, v2 P / R / F1 |
| --- | ---: | --- |
| category | 8 | 0.75 / 0.75 / 0.75 |
| store_id | 7 | 0.86 / 0.86 / 0.86 |
| incident_date | 6 | 0.80 / 0.67 / 0.73 |
| vendor | 1 | - / 0.00 / 0.00 |
| dollar_impact | 4 | 0.75 / 0.75 / 0.75 |
| severity | 2 | - / 0.00 / 0.00 |

| | stub-deterministic-v1, v2 |
| --- | ---: |
| documents | 8 |
| all fields right | 4 |
| flagged | 7 |
| wrong and flagged | 3 |
| wrong and not flagged | 1 |
| rejected | 0 |
| calls | 0 |
| repair calls | 0 |
| wrong values removed | 0 |
| correct values removed | 0 |
| seconds per document | median 0.0, p95 0 |
| tokens per document | input 0, output 0 |

## public

| Field | Labelled | stub-deterministic-v1, v2 P / R / F1 |
| --- | ---: | --- |
| category | 25 | 0.56 / 0.56 / 0.56 |
| store_id | 0 | - / - / - |
| incident_date | 22 | 0.76 / 0.86 / 0.81 |
| vendor | 6 | - / 0.00 / 0.00 |
| dollar_impact | 4 | 1.00 / 1.00 / 1.00 |
| severity | 0 | - / - / - |

| | stub-deterministic-v1, v2 |
| --- | ---: |
| documents | 25 |
| all fields right | 4 |
| flagged | 25 |
| wrong and flagged | 21 |
| wrong and not flagged | 0 |
| rejected | 0 |
| calls | 0 |
| repair calls | 0 |
| wrong values removed | 0 |
| correct values removed | 0 |
| seconds per document | median 0, p95 0 |
| tokens per document | input 0, output 0 |

## synthetic

| Field | Labelled | stub-deterministic-v1, v2 P / R / F1 |
| --- | ---: | --- |
| category | 60 | 0.93 / 0.93 / 0.93 |
| store_id | 55 | 1.00 / 1.00 / 1.00 |
| incident_date | 60 | 1.00 / 1.00 / 1.00 |
| vendor | 60 | 1.00 / 1.00 / 1.00 |
| dollar_impact | 55 | 1.00 / 1.00 / 1.00 |
| severity | 50 | 1.00 / 1.00 / 1.00 |

| | stub-deterministic-v1, v2 |
| --- | ---: |
| documents | 60 |
| all fields right | 56 |
| flagged | 5 |
| wrong and flagged | 4 |
| wrong and not flagged | 0 |
| rejected | 0 |
| calls | 0 |
| repair calls | 0 |
| wrong values removed | 0 |
| correct values removed | 0 |
| seconds per document | median 0.0, p95 0 |
| tokens per document | input 0, output 0 |
