import csv,html
from pathlib import Path
root=Path(__file__).resolve().parents[1]
data=root/"data"
(root/'previews').mkdir(exist_ok=True)
def total(rows,key):return sum(float(row[key]) for row in rows)
def rows(file):
 with (data/file).open(encoding='utf-8') as f:return list(csv.DictReader(f))
e=rows('demo_ecommerce_daily.csv');m=rows('demo_marketing_daily.csv');c=rows('demo_crm_cohorts.csv');i=rows('demo_inventory_snapshots.csv');latest=max(x['snapshot_date'] for x in i);i=[x for x in i if x['snapshot_date']==latest]
views=[('ecommerce-overview','E-commerce overview', [('Revenue (BRL)',total(e,'revenue_brl')),('Orders',total(e,'orders')),('Sessions',total(e,'sessions'))], [('Revenue / '+k,total([x for x in e if x['channel']==k],'revenue_brl')) for k in sorted({x['channel'] for x in e})]),
 ('marketing-performance','Marketing performance',[('Media spend (BRL)',total(m,'ad_spend_brl')),('Attributed revenue',total(m,'attributed_revenue_brl')),('Contribution after media',total(m,'attributed_revenue_brl')-total(m,'ad_spend_brl')-total(m,'variable_cost_brl'))],[('Revenue / '+k,total([x for x in m if x['channel']==k],'attributed_revenue_brl')) for k in sorted({x['channel'] for x in m})]),
 ('crm-funnel','CRM cohort funnel',[('Leads',total(c,'leads')),('Won',total(c,'won')),('Booked value (BRL)',total(c,'booked_revenue_brl'))],[(k,total(c,k)) for k in ('leads','qualified','quoted','won')]),
 ('inventory-operations','Inventory: '+latest,[('Physical units',total(i,'stock_units')),('Reserved units',total(i,'reserved_units')),('Physical cost (BRL)',sum(float(x['stock_units'])*float(x['unit_cost_brl']) for x in i))],[(x['sku']+' available',float(x['stock_units'])-float(x['reserved_units'])) for x in i])]
for slug,title,kpis,bars in views:
 body=f'<svg xmlns="http://www.w3.org/2000/svg" width="1100" height="620" viewBox="0 0 1100 620" role="img" aria-label="{html.escape(title)} fictional dataset preview"><rect width="1100" height="620" fill="#11151d"/><g font-family="Arial,sans-serif" fill="#f4f7ff"><text x="50" y="55" font-size="14" fill="#8fb8ff">ELUNA LAB / FICTIONAL DATA / STANDALONE PREVIEW</text><text x="50" y="108" font-size="36">{html.escape(title)}</text>'
 for n,(label,value) in enumerate(kpis):
  x=50+n*340;body+=f'<rect x="{x}" y="150" width="315" height="110" rx="12" fill="#202938"/><text x="{x+20}" y="181" font-size="15" fill="#b4c4dc">{html.escape(label)}</text><text x="{x+20}" y="230" font-size="32">{value:,.0f}</text>'
 maximum=max(v for _,v in bars) or 1
 for n,(label,value) in enumerate(bars):
  y=320+n*58;body+=f'<text x="50" y="{y+20}" font-size="16">{html.escape(label)}</text><rect x="290" y="{y}" width="{max(value/maximum*610,1):.1f}" height="28" rx="4" fill="#669eff"/><text x="{310+value/maximum*610:.1f}" y="{y+21}" font-size="16">{value:,.0f}</text>'
 body+='<text x="50" y="585" font-size="14" fill="#aab8cc">Reproducible CSV fixture. This is not a published Looker Studio report.</text></g></svg>'
 (root/'previews'/f'{slug}.svg').write_text(body,encoding='utf-8')
