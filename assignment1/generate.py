import random,json,collections
from datetime import date,timedelta
from pathlib import Path
from copy import deepcopy
r=random.Random(75021)
def save(name,obj):
    Path(name+'.json').write_text(json.dumps(obj,indent=2))
def day(n):
    return {'$date':(date(2026,1,1)+timedelta(days=n)).isoformat()+'T00:00:00Z'}
cities=['Delhi','Noida','Gurugram']
members=[dict(_id=i,profile=dict(city=r.choice(cities),age=r.randint(18,65))) for i in range(1,301)]
plans=[dict(_id=i,days=n,fee=f) for i,n,f in [(1,30,1500),(2,90,3900),(3,180,6900)]]
terms=[]
visits=[]
for m in members:
    start=r.randrange(90)
    while start<181:
        p=r.choice(plans)
        end=start+p['days']
        t=dict(_id=len(terms)+1,member=m['_id'],plan=p['_id'],start=day(start),end=day(end))
        terms.append(t)
        for n in range(start,min(end,181)):
            if r.random()<0.20:
                visits.append(dict(_id=len(visits)+1,term=t['_id'],day=day(n)))
        if r.random()>0.55:break
        start=end
data=dict(members=members,plans=plans,terms=terms,visits=visits)
raw=deepcopy(data)
for m in raw['members'][:6]:m['profile']['city']=' '+m['profile']['city'].upper()
for m in raw['members'][6:14]:m['profile']['age']=str(m['profile']['age'])
raw['members'][14]['profile']['age']=None
raw['members'][15]['profile']['age']=190
for t in raw['terms'][:4]:t['end']=day(-1)
v=raw['visits']
v.extend(deepcopy(v[:5]))
v.extend([dict(_id=len(v)+1,term=99999,day=day(1)),dict(_id=len(v)+2,term=1,day=day(-1))])
save('raw',raw)
log=collections.Counter()
def clean(src):
    d=deepcopy(src)
    for m in d['members']:
        p=m['profile']
        if p['city'] not in cities:
            p['city']=p['city'].strip().title()
            log['City standardised']+=1
        if isinstance(p['age'],str):
            p['age']=int(p['age'])
            log['Age converted']+=1
        if p['age'] is None:log['Missing age retained']+=1
        elif not 18<=p['age']<=65:
            p['age']=None
            log['Invalid age set to null']+=1
    for rows in [d['members'],d['plans'],d['terms']]:
        assert len(set(x['_id'] for x in rows))==len(rows)
    for p in d['plans']:
        assert type(p['fee']) is int and p['fee']>0 and p['days'] in (30,90,180)
    for t in d['terms']:
        assert t['member'] in {m['_id'] for m in d['members']}
        p=next(p for p in d['plans'] if p['_id']==t['plan'])
        start=date.fromisoformat(t['start']['$date'][:10])
        expected=day((start-date(2026,1,1)).days+p['days'])
        if t['end']!=expected:
            t['end']=expected
            log['End date recalculated']+=1
    lookup={t['_id']:t for t in d['terms']}
    seen=set()
    keep=[]
    for v in d['visits']:
        key=(v['term'],v['day']['$date'])
        t=lookup.get(v['term'])
        if key in seen:log['Duplicate visit removed']+=1
        elif not t:log['Orphan removed']+=1
        elif not t['start']['$date']<=key[1]<min(t['end']['$date'],day(181)['$date']):log['Outside term removed']+=1
        else:
            keep.append(v)
            seen.add(key)
    d['visits']=keep
    assert len(set(v['_id'] for v in keep))==len(keep)
    return d
d=clean(raw)
before=dict(log)
log.clear()
assert clean(d)==d and dict(log)=={'Missing age retained':2}
assert d['visits']==visits and d['terms']==terms
save('clean',d)
save('samples',{k:a[0] for k,a in d.items()})
save('audit',dict(raw={k:len(a) for k,a in raw.items()},actions=before,clean={k:len(a) for k,a in d.items()},repeat=dict(log)))
q={}
for c in d:q['Count '+c]={'count':c,'query':{}}
q['Delhi members']={'find':'members','filter':{'profile.city':'Delhi'},'projection':{'profile.age':1},'sort':{'_id':1},'limit':5}
q['Fee order']={'find':'plans','filter':{},'sort':{'fee':-1}}
q['Active on June 30']={'count':'terms','query':{'start':{'$lte':day(180)},'end':{'$gt':day(180)}}}
q['Unreported age']={'count':'members','query':{'profile.age':None}}
def agg(name,c,*steps):
    q[name]=dict(aggregate=c,pipeline=list(steps),cursor={})
def join(c,key):
    return [{'$lookup':{'from':c,'localField':key,'foreignField':'_id','as':'row'}},{'$unwind':'$row'}]
agg('Plan sales','terms',*join('plans','plan'),{'$group':{'_id':'$plan','sold':{'$sum':1},'INR':{'$sum':'$row.fee'}}},{'$sort':{'_id':1}})
agg('Visits by city','visits',*join('terms','term'),{'$project':{'member':'$row.member'}},*join('members','member'),{'$group':{'_id':'$row.profile.city','visits':{'$sum':1}}},{'$sort':{'visits':-1,'_id':1}})
agg('Frequent attendees','visits',*join('terms','term'),{'$group':{'_id':'$row.member','visits':{'$sum':1}}},{'$sort':{'visits':-1,'_id':1}},{'$limit':5})
save('queries',q)
print(Path('audit.json').read_text())
