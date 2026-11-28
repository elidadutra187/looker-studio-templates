# E-commerce overview — reproducible template

**Status:** dashboard specification with synthetic data. This is not a hosted Looker Studio report.

## Data
Import [demo_ecommerce_daily.csv](../data/demo_ecommerce_daily.csv) to a new Google Sheet and connect that sheet as a Looker Studio data source. Set `date` to Date, `channel` to Text and metrics to Number/Currency (BRL).

## Page layout
- Top row: date-range control and channel filter.
- KPI scorecards: SUM(revenue_brl), SUM(orders), SUM(ad_spend_brl), SUM(sessions).
- Time series: revenue and orders by date.
- Table: channel, revenue, spend, orders, conversion, ROAS and CAC.

## Calculated fields
Use ratios of aggregated numerators and denominators, not averages of daily ratios.

| Metric | Formula |
|---|---|
| Conversion rate | CASE WHEN SUM(sessions) > 0 THEN SUM(orders) / SUM(sessions) ELSE NULL END |
| Average order value | CASE WHEN SUM(orders) > 0 THEN SUM(revenue_brl) / SUM(orders) ELSE NULL END |
| ROAS | CASE WHEN SUM(ad_spend_brl) > 0 THEN SUM(revenue_brl) / SUM(ad_spend_brl) ELSE NULL END |
| Paid-media CAC | CASE WHEN SUM(new_customers) > 0 THEN SUM(ad_spend_brl) / SUM(new_customers) ELSE NULL END |

Format conversion as percent and currency as BRL. Paid-media CAC is not fully loaded CAC; ROAS is not profitability. Keep attribution definitions consistent and do not mix organic revenue with paid-attributed ROAS when evaluating paid performance.

## Verification
Compare totals against the synthetic CSV. Filter a channel and date; verify that ratios recalculate. No production credentials or real customer data are needed.
