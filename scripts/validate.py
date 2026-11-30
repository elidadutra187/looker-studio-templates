import csv,datetime,math,xml.etree.ElementTree as ET
from pathlib import Path
root=Path(__file__).resolve().parents[1]
datasets={
 'demo_ecommerce_daily.csv':('date','channel'),
 'demo_marketing_daily.csv':('date','channel'),
 'demo_crm_cohorts.csv':('cohort_date','source'),
 'demo_inventory_snapshots.csv':('snapshot_date','sku')}
loaded={}
for filename,grain in datasets.items():
    with (root/'data'/filename).open(encoding='utf-8') as f:rows=list(csv.DictReader(f))
    assert rows and len({tuple(row[k] for k in grain) for row in rows})==len(rows),filename
    for row in rows:
        datetime.date.fromisoformat(row[grain[0]])
        for key,value in row.items():
            if key not in (*grain,'product_name'):
                n=float(value);assert math.isfinite(n) and n>=0,(filename,key)
        if 'leads' in row and 'qualified' in row:assert int(row['leads'])>=int(row['qualified'])>=int(row['quoted'])>=int(row['won'])
        if 'stock_units' in row:assert int(row['stock_units'])>=int(row['reserved_units'])
    loaded[filename]=rows
def total(rows,key):return sum(float(r[key]) for r in rows)
m=loaded['demo_marketing_daily.csv']
assert total(m,'attributed_revenue_brl')==8300 and total(m,'ad_spend_brl')==2550
assert total(m,'attributed_revenue_brl')-total(m,'ad_spend_brl')-total(m,'variable_cost_brl')==1950
c=loaded['demo_crm_cohorts.csv'];assert total(c,'leads')==155 and total(c,'won')==22
i=[r for r in loaded['demo_inventory_snapshots.csv'] if r['snapshot_date']=='2026-01-02']
assert total(i,'stock_units')==21 and total(i,'reserved_units')==3
assert sum(float(r['stock_units'])*float(r['unit_cost_brl']) for r in i)==342
previews=list((root/'previews').glob('*.svg'));assert len(previews)==4
for p in previews:assert ET.parse(p).getroot().attrib['viewBox']=='0 0 1100 620'
print('Four fictional datasets: unique grain, nonnegative values, funnel nesting, stock and reconciliation verified')
