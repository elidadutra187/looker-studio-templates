# Marketing performance

**Status:** build specification with fictional CSV and a standalone preview, not a hosted Looker Studio report.

## Setup
Import [the CSV](../data/demo_marketing_daily.csv) into a new Google Sheet, connect it as its own Looker Studio source and apply [the field dictionary](../DATA-DICTIONARY.md). Dimensions: `date, channel`. Keep datasets separate unless a grain-safe join is designed.

## Layout
Scorecards for spend, attributed revenue and contribution; time series by date; channel table with CTR, CPC, CAC and ROAS. Attribution and currency labels stay visible.

## Calculated fields

| Metric | Formula |
|---|---|
| CTR | `CASE WHEN SUM(impressions) > 0 THEN SUM(clicks) / SUM(impressions) ELSE NULL END` |
| CPC | `CASE WHEN SUM(clicks) > 0 THEN SUM(ad_spend_brl) / SUM(clicks) ELSE NULL END` |
| Media CAC | `CASE WHEN SUM(new_customers) > 0 THEN SUM(ad_spend_brl) / SUM(new_customers) ELSE NULL END` |
| Attributed ROAS | `CASE WHEN SUM(ad_spend_brl) > 0 THEN SUM(attributed_revenue_brl) / SUM(ad_spend_brl) ELSE NULL END` |
| Contribution after media | `SUM(attributed_revenue_brl) - SUM(variable_cost_brl) - SUM(ad_spend_brl)` |

Use aggregated ratios for scorecards. Row-level fields must be created in the data source, then summed at the selected grain. Test formula syntax and field types in your current Looker Studio connector.

## Limitations and acceptance
Media CAC excludes payroll and tools; contribution excludes fixed costs. Zero spend gives undefined ROAS. Do not average channel ratios or compare to universal targets.

Reconcile totals to CSV, filter one dimension, check a zero denominator and confirm no duplicate join. [Preview](../previews/marketing-performance.svg) is generated from the fixture, not captured from Looker Studio. No external account or report was created.
