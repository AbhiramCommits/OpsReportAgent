# Extraction results

Written by `scripts/evaluate_models.py report`.

## hard

| Field | Labelled | Qwen/Qwen2.5-7B-Instruct, v2 P / R / F1 | Qwen/Qwen2.5-7B-Instruct, v3 P / R / F1 | stub-deterministic-v1, v2 P / R / F1 |
| --- | ---: | --- | --- | --- |
| category | 8 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 0.75 / 0.75 / 0.75 |
| store_id | 7 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 0.86 / 0.86 / 0.86 |
| incident_date | 6 | 1.00 / 0.83 / 0.91 | 1.00 / 0.83 / 0.91 | 0.80 / 0.67 / 0.73 |
| vendor | 1 | 0.50 / 1.00 / 0.67 | 0.50 / 1.00 / 0.67 | - / 0.00 / 0.00 |
| dollar_impact | 4 | 0.75 / 0.75 / 0.75 | 0.75 / 0.75 / 0.75 | 0.75 / 0.75 / 0.75 |
| severity | 2 | 0.50 / 0.50 / 0.50 | 0.50 / 0.50 / 0.50 | - / 0.00 / 0.00 |

| | Qwen/Qwen2.5-7B-Instruct, v2 | Qwen/Qwen2.5-7B-Instruct, v3 | stub-deterministic-v1, v2 |
| --- | ---: | ---: | ---: |
| documents | 8 | 8 | 8 |
| all fields right | 6 | 6 | 4 |
| flagged | 5 | 4 | 7 |
| wrong and flagged | 2 | 2 | 3 |
| wrong and not flagged | 0 | 0 | 1 |
| rejected | 0 | 0 | 0 |
| calls | 25 | 25 | 0 |
| repair calls | 1 | 1 | 0 |
| wrong values removed | 0 | 0 | 0 |
| correct values removed | 2 | 2 | 0 |
| seconds per document | median 7.68, p95 10.55 | median 7.71, p95 10.72 | median 0.0, p95 0 |
| tokens per document | input 2914, output 267 | input 2556, output 266 | input 0, output 0 |

## public

| Field | Labelled | Qwen/Qwen2.5-7B-Instruct, v2 P / R / F1 | Qwen/Qwen2.5-7B-Instruct, v3 P / R / F1 | stub-deterministic-v1, v2 P / R / F1 |
| --- | ---: | --- | --- | --- |
| category | 25 | 1.00 / 0.48 / 0.65 | 1.00 / 1.00 / 1.00 | 0.56 / 0.56 / 0.56 |
| store_id | 0 | - / - / - | - / - / - | - / - / - |
| incident_date | 22 | 0.86 / 0.27 / 0.41 | 0.84 / 0.95 / 0.89 | 0.76 / 0.86 / 0.81 |
| vendor | 6 | 1.00 / 0.50 / 0.67 | 0.56 / 0.83 / 0.67 | - / 0.00 / 0.00 |
| dollar_impact | 4 | 1.00 / 0.50 / 0.67 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 |
| severity | 0 | - / - / - | - / - / - | - / - / - |

| | Qwen/Qwen2.5-7B-Instruct, v2 | Qwen/Qwen2.5-7B-Instruct, v3 | stub-deterministic-v1, v2 |
| --- | ---: | ---: | ---: |
| documents | 25 | 25 | 25 |
| all fields right | 8 | 18 | 4 |
| flagged | 23 | 8 | 25 |
| wrong and flagged | 16 | 0 | 21 |
| wrong and not flagged | 1 | 7 | 0 |
| rejected | 13 | 0 | 0 |
| calls | 88 | 77 | 0 |
| repair calls | 13 | 2 | 0 |
| wrong values removed | 2 | 2 | 0 |
| correct values removed | 0 | 0 | 0 |
| seconds per document | median 10.22, p95 12.7 | median 9.15, p95 10.13 | median 0, p95 0 |
| tokens per document | input 4479, output 331 | input 3255, output 304 | input 0, output 0 |

## synthetic

| Field | Labelled | Qwen/Qwen2.5-7B-Instruct, v2 P / R / F1 | Qwen/Qwen2.5-7B-Instruct, v3 P / R / F1 | stub-deterministic-v1, v2 P / R / F1 |
| --- | ---: | --- | --- | --- |
| category | 60 | 0.93 / 0.92 / 0.92 | 0.92 / 0.92 / 0.92 | 0.93 / 0.93 / 0.93 |
| store_id | 55 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 |
| incident_date | 60 | 1.00 / 0.98 / 0.99 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 |
| vendor | 60 | 1.00 / 0.98 / 0.99 | 1.00 / 0.92 / 0.96 | 1.00 / 1.00 / 1.00 |
| dollar_impact | 55 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 |
| severity | 50 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 |

| | Qwen/Qwen2.5-7B-Instruct, v2 | Qwen/Qwen2.5-7B-Instruct, v3 | stub-deterministic-v1, v2 |
| --- | ---: | ---: | ---: |
| documents | 60 | 60 | 60 |
| all fields right | 55 | 50 | 56 |
| flagged | 7 | 7 | 5 |
| wrong and flagged | 5 | 4 | 4 |
| wrong and not flagged | 0 | 6 | 0 |
| rejected | 1 | 0 | 0 |
| calls | 181 | 180 | 0 |
| repair calls | 1 | 0 | 0 |
| wrong values removed | 0 | 0 | 0 |
| correct values removed | 0 | 0 | 0 |
| seconds per document | median 8.18, p95 8.88 | median 8.18, p95 8.81 | median 0.0, p95 0 |
| tokens per document | input 2868, output 271 | input 2521, output 272 | input 0, output 0 |
