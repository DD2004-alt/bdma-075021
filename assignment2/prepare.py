import csv,json,collections,datetime
from pathlib import Path
def save(name,obj):
    Path(name+'.json').write_text(json.dumps(obj,indent=2))
data={}
for file,col in [('day','daily'),('hour','hourly')]:
    rows=[]
    for x in csv.DictReader(open(file+'.csv')):
        assert all(x.values())
        date=datetime.date.fromisoformat(x['dteday'])
        r={k:int(x[k]) for k in ['workingday','casual','registered','cnt']+(['hr'] if col=='hourly' else [])}
        assert r['cnt']==r['casual']+r['registered'] and min(r.values())>=0
        assert r.get('hr',0)<24 and r['workingday']==int(date.weekday()<5 and x['holiday']=='0')
        r['date']=date.isoformat()
        r['_id']=r['date']+('T%02d'%r['hr'] if 'hr' in r else '')
        rows.append(r)
    assert len({r['_id'] for r in rows})==len(rows)
    data[col]=rows
days={r['date']:r for r in data['daily']}
hours=collections.defaultdict(list)
for r in data['hourly']:
    assert r['workingday']==days[r['date']]['workingday']
    hours[r['date']].append(r)
assert len(days)==len(hours)==731
for date,d in days.items():
    for k in ['cnt','casual','registered']:
        assert d[k]==sum(x[k] for x in hours[date])
save('clean',data)
save('audit',dict(days=len(days),hours=len(data['hourly']),absent_slots=24*len(days)-len(data['hourly']),total=sum(x['cnt'] for x in days.values()),duplicate_keys=0,missing_cells=0,unmatched_dates=0,daily_discrepancies=0,removed=0))
queries={}
for col,key,metric in [('hourly',{'work':'$workingday','hour':'$hr'},'cnt'),('daily',{'work':'$workingday'},'casual')]:
    queries[col]=dict(aggregate=col,pipeline=[{'$group':{'_id':key,'observations':{'$sum':1},'rentals':{'$sum':'$'+metric},'mean':{'$avg':'$'+metric}}},{'$sort':{'_id.work':-1,'mean':-1,'_id.hour':1}}],cursor={})
save('queries',queries)
print(Path('audit.json').read_text())
