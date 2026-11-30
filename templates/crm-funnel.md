# CRM cohort funnel

**Status:** build specification with fictional CSV and a standalone preview, not a hosted Looker Studio report.

## Setup
Import [the CSV](../data/demo_crm_cohorts.csv) into a new Google Sheet, connect it as its own Looker Studio source and apply [the field dictionary](../DATA-DICTIONARY.md). Dimensions: `cohort_date, source`. Keep datasets separate unless a grain-safe join is designed.

## Layout
Date/source filters; lead/qualified/quoted/won scorecards and sequential funnel; cohort table with all four conversion rates and booked revenue.

## Calculated fields

| Metric | Formula |
|---|---|
| Qualification rate | `CASE WHEN SUM(leads) > 0 THEN SUM(qualified) / SUM(leads) ELSE NULL END` |
| Quote rate | `CASE WHEN SUM(qualified) > 0 THEN SUM(quoted) / SUM(qualified) ELSE NULL END` |
| Win from quoted | `CASE WHEN SUM(quoted) > 0 THEN SUM(won) / SUM(quoted) ELSE NULL END` |
| End-to-end win rate | `CASE WHEN SUM(leads) > 0 THEN SUM(won) / SUM(leads) ELSE NULL END` |

Use aggregated ratios for scorecards. Row-level fields must be created in the data source, then summed at the selected grain. Test formula syntax and field types in your current Looker Studio connector.

## Limitations and acceptance
Only compare equally mature cohorts observed at a common cutoff. Stage counts must refer to the same leads. Do not call booked value cash collected or causal experiment impact.

Reconcile totals to CSV, filter one dimension, check a zero denominator and confirm no duplicate join. [Preview](../previews/crm-funnel.svg) is generated from the fixture, not captured from Looker Studio. No external account or report was created.
