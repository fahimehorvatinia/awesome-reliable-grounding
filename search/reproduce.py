"""Verify archived counts (default) or rerun exact index requests with --online.
The online option needs requests. Different index snapshots may return different counts.
"""
from pathlib import Path
import re, sys, csv, collections, time
from datetime import date
from filters import pick_db,pick_ieee,inv,norm
root=Path(__file__).resolve().parent
def read(name):
 with (root/name).open(encoding='utf-8-sig') as f:
  return list(csv.DictReader(f))
queries=read('queries.csv')
for tag in ['DBLP','OpenAlex','IEEE-publisher']:
 data=read(tag+'_records.csv')
 assert len(data)==len({r['id'] for r in data})
 if tag=='DBLP':assert all(int(r['candidate'])==pick_db(r['title']) for r in data)
 for row in queries:
  if row['service']!=tag:continue
  ids=[r for r in data if row['query_id'] in r['query_ids'].split('|')]
  assert len(ids)==int(row['hits']) and sum(int(r['candidate']) for r in ids)==int(row['candidate_records']), row
 groups=[(tag,lambda q:True)]
 if tag=='DBLP':groups.append(('DBLP core',lambda q:int(q[1:])<=14))
 for group,pred in groups:
  subset=[r for r in data if any(pred(q) for q in r['query_ids'].split('|'))]
  n=sum(sum(pred(q) for q in r['query_ids'].split('|')) for r in subset)
  flagged=[r for r in subset if int(r['candidate'])]
  print(group, 'rows',n,'IDs',len(subset),'flagged IDs',len(flagged),'flagged titles',len({norm(r['title']) for r in flagged}))
assert {r['identifier'] for r in read('OpenAlex_screen.csv')}=={r['id'] for r in read('OpenAlex_records.csv')}
if '--online' in sys.argv:
 import requests
 out=root/('new_search_'+str(date.today()))
 out.mkdir(exist_ok=True)
 for row in queries:
  tag,qid,request=[row[k] for k in ['service','query_id','query_or_request']]
  try:
   if tag=='DBLP':
    r=requests.get('https://sparql.dblp.org/sparql',params={'query':request},headers={'Accept':'application/sparql-results+json'},timeout=70)
   else:r=requests.get(request,timeout=40)
   r.raise_for_status(); data=r.json()
   if tag=='DBLP':rows=[(b['p']['value'],b['t']['value'],int(pick_db(b['t']['value']))) for b in data['results']['bindings']]
   else:
    if data['meta']['count']>len(data['results']):print('Incomplete page',qid,data['meta']['count'])
    rows=[(w['id'],w.get('title') or '',int(tag=='OpenAlex' or pick_ieee((w.get('title') or '')+' '+inv(w)))) for w in data['results']]
   print(qid,len(rows),sum(r[2] for r in rows))
   with (out/(qid+'.csv')).open('w',newline='',encoding='utf-8-sig') as f:
    writer=csv.writer(f,lineterminator='\n');writer.writerow(['id','title','candidate']);writer.writerows(rows)
  except Exception as err:print('Error',qid,str(err))
  time.sleep(3)
