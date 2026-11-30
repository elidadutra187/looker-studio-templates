# Data dictionary and grain

All datasets are fictional, BRL-denominated and independent examples. Dates are
ISO calendar dates, not event timestamps; no time-zone conversion is implied.
Set date fields to Date (YYYY-MM-DD), identifiers/dimensions to Text, counts to
Number and BRL fields to Currency. Missing values are unknown, never silently
zero. IDs are stable; duplicate product names do not join records.

| Dataset | Unique row grain | Meaning |
|---|---|---|
| demo_ecommerce_daily | date + channel | Channel-attributed sessions, orders, revenue, paid spend and first-time customers |
| demo_marketing_daily | date + channel | Fictional paid campaign channel totals; no cross-channel double attribution |
| demo_crm_cohorts | cohort_date + source | Same lead cohort observed at a common cutoff; stage counts are nested |
| demo_inventory_snapshots | snapshot_date + sku | One product stock snapshot; select one date before aggregating |

## Fields

- `date`, `cohort_date`, `snapshot_date`: grouping date. CRM dates identify
  acquisition cohorts, not dates when each stage was reached.
- `channel`, `source`: fictional acquisition grouping, no personal identifier.
- `sessions`: visits attributed to that channel; `orders`: completed orders.
- `revenue_brl`: channel-attributed revenue; not profit or cash settled.
- `ad_spend_brl`: media spend only, excluding agency, payroll and tools.
- `new_customers`: first-time customers attributed to the channel; not orders.
- `impressions`, `clicks`, `leads`: counts at the defined paid funnel stages.
- `attributed_orders`, `attributed_revenue_brl`: attributed order totals under
  one fictional click-based model and one seven-day window. This is a fixture
  assumption, not a recommended attribution model or an actual provider result.
- `variable_cost_brl`: product/fulfillment/transaction costs attributed to those
  orders. Contribution after media subtracts this plus media, excluding fixed costs.
- `qualified`, `quoted`, `won`: nested counts from the same lead cohort. A quote
  is not revenue; `booked_revenue_brl` is won deal value, not payment collected.
- `sku`, `product_name`: stable product identity and display text.
- `stock_units`: physical stock including reserved stock; `reserved_units`:
  allocated stock still physically on hand. Available = stock - reserved.
- `reorder_point`: fictional review threshold, not an automatic purchase rule.
- `unit_cost_brl`: fictional acquisition cost per unit; inventory value uses
  physical units, not available units. It is not potential sales revenue.

Do not join daily marketing to CRM cohorts or inventory snapshots by date and
then sum metrics: these are different grains and would duplicate totals. Build
separate sources/pages. A real blended report needs explicit allocation and keys.
