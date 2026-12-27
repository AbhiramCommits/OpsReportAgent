# Weekly Operations Rollup — `public-v3`

_Generated 2026-12-27 06:37:07 UTC · 25-week window · 2008-06-18 to 2026-04-24_

## Executive summary

OpsReportAgent processed 25 operations documents across 25 weeks (2008-06-18 to 2026-04-24), with a total estimated dollar impact of 1,135,738.03. The highest-volume category was Food Safety with 10 incidents and 0.00 of estimated impact. Severity mix: (not stated) 25. 8 extraction(s) fell below the confidence threshold and were routed to the human review queue.

**Highlights**

- 25 documents processed over 25 weeks
- Food Safety: 10 incidents, 0.00 impact
- Top vendor by volume: WinCo Foods LLC (1 documents)
- 1,135,738.03 total estimated impact
- 8 extraction(s) flagged for human review

## Headline metrics

| metric | value |
| --- | ---: |
| documents processed | 25 |
| total estimated dollar impact | 1,135,738.03 |
| flagged for human review | 8 |
| review rate | 32.0% |
| distinct stores | 0 |
| distinct vendors | 9 |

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
| docx | 7 |
| eml | 8 |
| pdf | 10 |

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
| Food Safety | 10 | 0.00 |
| Inventory Shrink | 8 | 1,135,738.03 |
| Safety Incident | 7 | 0.00 |

### Incidents per week

| week starting | documents |
| --- | ---: |
| 2008-06-16 | 1 |
| 2008-09-22 | 1 |
| 2011-01-10 | 1 |
| 2012-12-03 | 1 |
| 2015-01-19 | 1 |
| 2016-04-11 | 1 |
| 2017-11-27 | 1 |
| 2023-07-31 | 1 |
| 2024-01-15 | 1 |
| 2024-02-19 | 1 |
| 2024-03-25 | 1 |
| 2024-04-01 | 1 |
| 2024-04-22 | 1 |
| 2024-10-21 | 1 |
| 2025-03-10 | 1 |
| 2025-05-19 | 1 |
| 2025-07-14 | 1 |
| 2025-08-25 | 1 |
| 2025-09-22 | 1 |
| 2025-10-06 | 1 |
| 2025-10-27 | 1 |
| 2025-11-03 | 1 |
| 2026-01-12 | 1 |
| 2026-03-09 | 1 |
| 2026-04-20 | 1 |

### Severity distribution

| severity | documents |
| --- | ---: |
| (not stated) | 25 |

### Top vendors by document volume

| vendor | documents |
| --- | ---: |
| Bedner Growers Inc. | 1 |
| Griffith Foods Inc. | 1 |
| Home Depot | 1 |
| Middlefield Original Cheese Cooperative | 1 |
| Peterson Company | 1 |
| Reser's Fine Foods, Inc. | 1 |
| Sprouts Farmers Market | 1 |
| VENTURA FOODS LLC | 1 |
| WinCo Foods LLC | 1 |

### Top stores by estimated impact

| store | estimated impact |
| --- | ---: |

## Scorecard — run `public-v3`

Documents scored: **25** · macro accuracy **0.947** · category accuracy **1.000**

| field | n | exact | accuracy |
| --- | ---: | ---: | ---: |
| category | 25 | 25 | 1.000 |
| store_id | 25 | 25 | 1.000 |
| incident_date | 25 | 21 | 0.840 |
| vendor | 25 | 21 | 0.840 |
| dollar_impact | 25 | 25 | 1.000 |
| severity | 25 | 25 | 1.000 |
| **macro** | 25 | | **0.947** |

### needs_review flag quality

| metric | value |
| --- | ---: |
| flagged | 8 |
| true positive | 0 |
| false positive | 8 |
| false negative | 7 |
| precision | 0.000 |
| recall | 0.000 |

### Category confusion matrix (gold x predicted)

```
gold \ pred              Food Safety  Inventory Shrink   Safety Incident
------------------------------------------------------------------------
Food Safety                       10                 0                 0
Inventory Shrink                   0                 8                 0
Safety Incident                    0                 0                 7
```

## Review queue

8 extraction(s) fell below the confidence threshold this period
(32.0% of all documents).
Use `opsreport review list --run-id public-v3` to triage and
`opsreport review fix` to log a correction.