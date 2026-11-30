# Looker Studio Templates

Four reproducible dashboard specifications with fictional datasets, exact grain,
field definitions, formulas and standalone visual previews. **No hosted Looker
Studio report or copyable report URL has been published from this repository.**

| Dashboard | Build guide | Data | Preview |
|---|---|---|---|
| E-commerce | [Guide](templates/ecommerce-overview.md) | [CSV](data/demo_ecommerce_daily.csv) | [Preview](previews/ecommerce-overview.svg) |
| Marketing | [Guide](templates/marketing-performance.md) | [CSV](data/demo_marketing_daily.csv) | [Preview](previews/marketing-performance.svg) |
| CRM | [Guide](templates/crm-funnel.md) | [CSV](data/demo_crm_cohorts.csv) | [Preview](previews/crm-funnel.svg) |
| Inventory | [Guide](templates/inventory-operations.md) | [CSV](data/demo_inventory_snapshots.csv) | [Preview](previews/inventory-operations.svg) |

![Marketing fictional dataset preview](previews/marketing-performance.svg)

## Reproduce

Import each CSV into a separate Google Sheet, connect each sheet to its own
Looker Studio source, apply [field types and grain](DATA-DICTIONARY.md), then
follow the build guide. Set chart ratios using aggregated sums. Reconcile
scorecards to the source CSV after filters. Inventory must select exactly one
snapshot date; CRM rates use the same lead cohort and observation cutoff.

Previews are generated SVGs using fixture totals. They are useful layout and
reconciliation references, not screenshots of reports created in Looker Studio.
No customer data, API credentials, paid connector or account is required for
these files. Report construction and connector formula validation remain a
manual step in your account. Data examples do not establish commercial results.

Revenue is not profit; media CAC is not fully loaded CAC. ROAS is undefined with
zero spend, and a blended revenue/spend ratio is not paid-attributed ROAS.
Do not average daily percentages or blend different grains without a join design.

See [Google's calculated-field documentation](https://docs.cloud.google.com/looker/docs/studio/about-calculated-fields),
[security policy](SECURITY.md) and [license](LICENSE).

Regenerate the previews: `python scripts/render_previews.py`. Validate fixture grain and reconciliation: `python scripts/validate.py`.
