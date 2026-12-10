#!/usr/bin/env python3
"""Rebuild the frozen CPI package from archived BLS JSON; no network needed."""
import csv, json, pathlib
ROOT=pathlib.Path(__file__).resolve().parents[1]
SERIES={
 'CUUR0000SA0':('All items','1982-1984=100'),
 'CUUR0000SERA01':('Televisions','December 2024=100'),
 'CUUR0000SEMD01':('Hospital services','December 1996=100'),
 'CUUR0000SEEB01':('College tuition and fees','1982-1984=100'),
 'CUUR0000SEEB03':('Day care and preschool','December 1990=100'),
 'CUUR0000SEHA':('Rent of primary residence','1982-1984=100'),
 'CUUR0000SAF11':('Food at home','1982-1984=100'),
 'CUUR0000SEMC01':("Physicians' services",'1982-1984=100')}
observations={k:{} for k in SERIES}
for p in sorted((ROOT/'archive').glob('bls-*.json')):
 obj=json.loads(p.read_text()); assert obj['status']=='REQUEST_SUCCEEDED'
 for series in obj['Results']['series']:
  sid=series['seriesID']
  if sid not in SERIES: continue
  for r in series['data']:
   if r['period']=='M13': continue
   date=f"{r['year']}-{r['period'][1:]}-01"
   assert date not in observations[sid],(sid,date)
   notes='; '.join(x['text'] for x in r.get('footnotes',[]) if x.get('text'))
   observations[sid][date]=(None if r['value']=='-' else float(r['value']),notes)
end=min(max(d for d,v in rows.items() if v[0] is not None) for rows in observations.values())
months=[f'{y}-{m:02}-01' for y in range(2000,2027) for m in range(1,13) if f'{y}-{m:02}-01'<=end]
rows=[]; summary=[]
for sid,(label,unit) in SERIES.items():
 obs=observations[sid]; base=obs['2000-01-01'][0]; recent=obs['2019-12-01'][0]; last=obs[end][0]
 for date in months:
  value,notes=obs.get(date,(None,'No observation returned by BLS API'))
  rows.append([date,sid,label,'' if value is None else value,'' if value is None else 100*value/base,'' if value is None else (value/base-1)*100,notes])
 summary.append([sid,label,base,last,(last/base-1)*100,recent,(last/recent-1)*100,end])
def write(path,header,rows):
 with (ROOT/path).open('w',newline='') as f:
  w=csv.writer(f,lineterminator='\n'); w.writerow(header); w.writerows(rows)
write('data/monthly.csv',['date','series_id','category','source_index','index_jan2000','change_since_jan2000_pct','footnote'],rows)
write('data/comparison.csv',['series_id','category','january_2000','latest_index','change_since_jan2000_pct','december_2019','change_since_dec2019_pct','latest_date'],summary)
write('data/series.csv',['series_id','category','source_unit','seasonal_adjustment','geography','source_url'],[[sid,name,unit,'Not seasonally adjusted','U.S. city average','https://data.bls.gov/timeseries/'+sid] for sid,(name,unit) in SERIES.items()])
print(json.dumps({'latest':end,'series':len(SERIES),'rows':len(rows),'missing_values':sum(r[3]=='' for r in rows),'summary':summary},indent=2))
