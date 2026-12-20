import json
from collections import Counter
d=json.load(open('clean.json'))
r=json.load(open('results.json'))
for k,a in d.items():assert len(a)==r['Count '+k]
m={x['_id']:x['profile']['city'] for x in d['members']}
t={x['_id']:x['member'] for x in d['terms']}
v=Counter(t[x['term']] for x in d['visits'])
cities=Counter(m[t[x['term']]] for x in d['visits'])
assert sorted(v.items(),key=lambda x:(-x[1],x[0]))[:5]==[(x['_id'],x['visits']) for x in r['Frequent attendees']]
assert dict(cities)=={x['_id']:x['visits'] for x in r['Visits by city']}
assert r['Fee order']==sorted(d['plans'],key=lambda p:-p['fee'])
assert r['Delhi members']==[dict(_id=x['_id'],profile=dict(age=x['profile']['age'])) for x in d['members'] if m[x['_id']]=='Delhi'][:5]
assert sum(x['profile']['age'] is None for x in d['members'])==r['Unreported age']
active=[x['member'] for x in d['terms'] if x['start']['$date'][:10]<='2026-06-30'<x['end']['$date'][:10]]
assert len(set(active))==len(active)==r['Active on June 30']
for p,row in zip(d['plans'],r['Plan sales'],strict=True):
    n=sum(x['plan']==p['_id'] for x in d['terms'])
    assert row==dict(_id=p['_id'],sold=n,INR=n*p['fee'])
print('All 11 results verified')
