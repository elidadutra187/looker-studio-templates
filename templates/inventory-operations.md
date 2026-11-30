# Inventory operations

**Status:** build specification with fictional CSV and a standalone preview, not a hosted Looker Studio report.

## Setup
Import [the CSV](../data/demo_inventory_snapshots.csv) into a new Google Sheet, connect it as its own Looker Studio source and apply [the field dictionary](../DATA-DICTIONARY.md). Dimensions: `snapshot_date, sku`. Keep datasets separate unless a grain-safe join is designed.

## Layout
Set a single-date filter before stock scorecards. Show SKU/product table, available stock bars, review flags and physical cost valuation. Aggregate the row-level fields with SUM only within that selected snapshot.

## Calculated fields

| Metric | Formula |
|---|---|
| Available units (row) | `stock_units - reserved_units` |
| Physical inventory cost (row) | `stock_units * unit_cost_brl` |
| Review flag (row) | `CASE WHEN stock_units - reserved_units <= reorder_point THEN 1 ELSE 0 END` |

Use aggregated ratios for scorecards. Row-level fields must be created in the data source, then summed at the selected grain. Test formula syntax and field types in your current Looker Studio connector.

## Limitations and acceptance
Never sum snapshots across dates. Filter exactly one snapshot date; a date range can duplicate stock. SKU identifies a product even when display names match. There is no sales velocity or reliable days-of-cover metric in this dataset.

Reconcile totals to CSV, filter one dimension, check a zero denominator and confirm no duplicate join. [Preview](../previews/inventory-operations.svg) is generated from the fixture, not captured from Looker Studio. No external account or report was created.
