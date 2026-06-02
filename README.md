<div align="center">
  <strong>φ</strong>
  <h1>Looker Studio Templates</h1>
  <p><em>Strategic dashboard templates for e-commerce analytics</em></p>
  <p>
    <a href="https://github.com/elidadutra187/looker-studio-templates">Repository</a> ·
    <a href="https://github.com/elidadutra187">GitHub Profile</a>
  </p>
</div>


## Positioning

This repository is part of the `φ` portfolio by [Élida Dutra](https://github.com/elidadutra187), focused on practical systems for e-commerce, automation, analytics, content generation and growth operations.

**Repository:** [elidadutra187/looker-studio-templates](https://github.com/elidadutra187/looker-studio-templates)  
**GitHub:** [https://github.com/elidadutra187](https://github.com/elidadutra187)  
**Purpose:** Strategic dashboard templates for e-commerce analytics


> Strategic dashboard templates for e-commerce analytics

## Overview

Looker Studio Templates provides ready-to-use dashboard structures for e-commerce analytics. Each template includes KPI definitions, recommended data schemas, and visualization best practices.

While Looker Studio dashboards can't be exported as code, this repository documents the complete structure so you can quickly rebuild them for your own data sources.

## Templates Included

### 1. E-commerce Overview Dashboard

**Purpose:** Executive-level view of store performance

**KPIs:**
- Revenue (daily, weekly, monthly)
- Orders count
- Average Order Value (AOV)
- Conversion Rate
- Top Products
- Revenue by Channel

**Data Schema:**
```sql
-- orders table
order_id, customer_id, order_date, total, status, channel, utm_source

-- order_items table
order_id, product_id, product_name, quantity, price, category

-- traffic table
date, source, medium, sessions, pageviews
```

### 2. Marketing Performance Dashboard

**Purpose:** Track marketing spend efficiency across channels

**KPIs:**
- ROAS by Channel
- CAC by Source
- Cost per Click (CPC)
- Click-Through Rate (CTR)
- Conversion by Campaign
- Budget Utilization

**Data Schema:**
```sql
-- ad_spend table
date, platform, campaign, adset, ad_id, spend, impressions, clicks

-- conversions table
date, platform, campaign, conversions, revenue
```

### 3. Customer Analytics Dashboard

**Purpose:** Understand customer behavior and lifetime value

**KPIs:**
- Customer Lifetime Value (LTV)
- Cohort Retention
- Purchase Frequency
- Churn Rate
- RFM Segments
- Repeat Purchase Rate

**Data Schema:**
```sql
-- customers table
customer_id, first_order_date, total_orders, total_revenue, last_order_date

-- orders table (for cohort analysis)
order_id, customer_id, order_date, total
```

### 4. Inventory & Operations Dashboard

**Purpose:** Monitor stock levels and fulfillment

**KPIs:**
- Stock Levels by SKU
- Days of Inventory
- Stockout Risk
- Fulfillment Time
- Return Rate
- Supplier Performance

**Data Schema:**
```sql
-- inventory table
sku, product_name, quantity, reorder_point, last_updated

-- fulfillment table
order_id, ship_date, delivery_date, carrier, status
```

## Project Structure

```
looker-studio-templates/
├── templates/
│   ├── ecommerce-overview.md
│   ├── marketing-performance.md
│   ├── customer-analytics.md
│   └── inventory-operations.md
├── schemas/
│   ├── bigquery-schema.sql
│   ├── google-sheets-template.xlsx
│   └── data-dictionary.md
├── docs/
│   ├── setup-guide.md
│   ├── data-connections.md
│   └── images/
├── README.md
└── LICENSE
```

## Quick Start

1. **Choose a template** from the `templates/` folder
2. **Set up your data source** using the schema in `schemas/`
3. **Create a new Looker Studio report**
4. **Connect your data source**
5. **Build visualizations** following the template spec

## Data Connection Options

| Source | Best For | Setup Complexity |
|--------|----------|------------------|
| Google Sheets | Small stores, quick start | Easy |
| BigQuery | Large stores, SQL skills | Medium |
| Google Analytics | Traffic analysis | Easy |
| Custom API | Real-time data | Hard |

## Visualization Best Practices

### Charts to Use

| Metric Type | Recommended Chart |
|-------------|-------------------|
| Trend over time | Line chart, Area chart |
| Part of whole | Pie chart, Stacked bar |
| Comparison | Bar chart, Column chart |
| Single KPI | Scorecard |
| Geographic | Map |
| Detailed data | Table |

### Color Guidelines

- **Green:** Positive metrics, growth
- **Red:** Negative metrics, decline
- **Blue:** Neutral/informational
- **Gray:** Comparison, previous period

### Filter Recommendations

Essential filters for e-commerce:
- Date range (with comparison)
- Channel/Source
- Product Category
- Customer Segment

## Use Cases

- **Daily Operations:** Monitor orders and fulfillment
- **Weekly Reviews:** Marketing performance analysis
- **Monthly Reports:** Executive summaries
- **Strategic Planning:** Customer cohort analysis

## Roadmap

- [ ] Real-time dashboard templates
- [ ] Multi-store comparison
- [ ] Predictive analytics views
- [ ] Mobile-optimized layouts

## Author

**Élida Dutra**
Growth Engineer | E-commerce | AI Marketing Automation

[![LinkedIn](https://img.shields.io/badge/LinkedIn-0077B5?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/elidadutra)
[![GitHub](https://img.shields.io/badge/GitHub-100000?style=for-the-badge&logo=github&logoColor=white)](https://github.com/elidadutra)

## License

MIT

---

<p align="center">
  <strong>φ</strong><br>
  <em>Building intelligent systems at the intersection of marketing, data, and AI</em>
</p>

<div align="center">
  <strong>φ</strong>
  <br />
  <sub>Built and maintained by <a href="https://github.com/elidadutra187">Élida Dutra</a>.</sub>
</div>

