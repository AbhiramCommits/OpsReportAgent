# Weekly Operations Rollup — `synthetic-v3`

_Generated 2026-12-27 06:37:10 UTC · 6-week window · 2026-08-31 to 2026-10-11_

## Executive summary

OpsReportAgent processed 60 operations documents across 6 weeks (2026-08-31 to 2026-10-11), with a total estimated dollar impact of 390,133.03. The highest-volume category was Vendor Delivery with 11 incidents and 35,726.13 of estimated impact. Store ST-010 carried the largest single-store impact at 40,889.73. Severity mix: High 19, Medium 19, (not stated) 10, Critical 7, Low 5. 7 extraction(s) fell below the confidence threshold and were routed to the human review queue.

**Highlights**

- 60 documents processed over 6 weeks
- Vendor Delivery: 11 incidents, 35,726.13 impact
- Top vendor by volume: Vertex Mechanical (5 documents)
- Highest-impact store: ST-010 (40,889.73)
- 390,133.03 total estimated impact
- 7 extraction(s) flagged for human review

## Headline metrics

| metric | value |
| --- | ---: |
| documents processed | 60 |
| total estimated dollar impact | 390,133.03 |
| flagged for human review | 7 |
| review rate | 11.7% |
| distinct stores | 18 |
| distinct vendors | 19 |

## Pipeline architecture

```mermaid
flowchart LR
  A["Mixed corpus: PDF / DOCX / EML / TXT"] --> B["Ingestion: normalise + sha256 dedupe"]
  B --> C[("documents")]
  C --> D["LangGraph StateGraph (per document)"]
  D --> L1["load"] --> L2["summarize"] --> L3["classify"] --> L4["extract"] --> L5["validate"] --> L6["persist"]
  L6 --> E[("extractions")]
  P[("prompt library: YAML + sha256")] -.-> L2
  P -.-> L3
  P -.-> L4
  E --> F{"confidence below threshold?"}
  F -->|yes| G["Human review queue"]
  F -->|no| R
  G --> H["review fix -> reviews audit log"]
  H --> I["re-score run"]
  E --> J["Scoring vs gold set"]
  I --> J
  J --> K[("scores")]
  E --> R["Weekly rollup report"]
  K --> R
  R --> S["reports/weekly_*.md + .html + figs/"]

```

## Documents by format

| format | documents |
| --- | ---: |
| docx | 20 |
| eml | 20 |
| pdf | 20 |

## Charts

### Incidents per week

![Incidents per week](figs/incidents_per_week.png)

### Category mix (document count)

![Category mix (document count)](figs/category_mix.png)

### Estimated dollar impact by category

![Estimated dollar impact by category](figs/dollar_by_category.png)

### Estimated dollar impact by store

![Estimated dollar impact by store](figs/dollar_by_store.png)

### Severity distribution

![Severity distribution](figs/severity_distribution.png)

### Review queue volume by category

![Review queue volume by category](figs/review_queue.png)

### Data flow (this run)

![Data flow (this run)](figs/data_flow.png)


## Aggregates

### Documents by category

| category | documents | estimated impact |
| --- | ---: | ---: |
| Vendor Delivery | 11 | 35,726.13 |
| Food Safety | 10 | 37,107.55 |
| Inventory Shrink | 9 | 46,679.78 |
| Facilities | 8 | 78,617.41 |
| POS/IT Outage | 8 | 48,256.12 |
| Safety Incident | 8 | 90,390.16 |
| Equipment Failure | 6 | 53,355.88 |

### Incidents per week

| week starting | documents |
| --- | ---: |
| 2026-08-31 | 10 |
| 2026-09-07 | 10 |
| 2026-09-14 | 10 |
| 2026-09-21 | 10 |
| 2026-09-28 | 10 |
| 2026-10-05 | 10 |

### Severity distribution

| severity | documents |
| --- | ---: |
| (not stated) | 10 |
| Critical | 7 |
| High | 19 |
| Low | 5 |
| Medium | 19 |

### Top vendors by document volume

| vendor | documents |
| --- | ---: |
| Ironwood Facilities | 5 |
| Vertex Mechanical | 5 |
| BluePeak Logistics | 4 |
| GreenLeaf Produce | 4 |
| Harbor Dairy Co | 4 |
| Sentinel Audit Group | 4 |
| Aegis Compliance Supply | 3 |
| Gridpoint Networks | 3 |
| Polar Mechanical | 3 |
| Ridgeline Distribution | 3 |

### Top stores by estimated impact

| store | estimated impact |
| --- | ---: |
| ST-010 | 40,889.73 |
| ST-008 | 35,834.11 |
| ST-016 | 34,308.95 |
| ST-011 | 31,612.45 |
| ST-019 | 29,144.07 |
| ST-006 | 28,220.34 |
| ST-002 | 27,635.94 |
| ST-007 | 25,095.91 |
| ST-001 | 22,758.90 |
| ST-005 | 22,314.43 |

## Scorecard — run `synthetic-v3`

Documents scored: **60** · macro accuracy **0.972** · category accuracy **0.917**

| field | n | exact | accuracy |
| --- | ---: | ---: | ---: |
| category | 60 | 55 | 0.917 |
| store_id | 60 | 60 | 1.000 |
| incident_date | 60 | 60 | 1.000 |
| vendor | 60 | 55 | 0.917 |
| dollar_impact | 60 | 60 | 1.000 |
| severity | 60 | 60 | 1.000 |
| **macro** | 60 | | **0.972** |

### needs_review flag quality

| metric | value |
| --- | ---: |
| flagged | 7 |
| true positive | 4 |
| false positive | 3 |
| false negative | 6 |
| precision | 0.571 |
| recall | 0.400 |

### Category confusion matrix (gold x predicted)

```
gold \ pred         Equipment Failure         Facilities        Food Safety   Inventory Shrink      POS/IT Outage    Safety Incident    Vendor Delivery
-------------------------------------------------------------------------------------------------------------------------------------------------------
Equipment Failure                   6                  0                  2                  0                  0                  0                  1
Facilities                          0                  8                  0                  0                  0                  0                  0
Food Safety                         0                  0                  8                  0                  0                  0                  1
Inventory Shrink                    0                  0                  0                  8                  0                  0                  0
POS/IT Outage                       0                  0                  0                  0                  8                  0                  0
Safety Incident                     0                  0                  0                  1                  0                  8                  0
Vendor Delivery                     0                  0                  0                  0                  0                  0                  9
```

## Review queue

7 extraction(s) fell below the confidence threshold this period
(11.7% of all documents).
Use `opsreport review list --run-id synthetic-v3` to triage and
`opsreport review fix` to log a correction.