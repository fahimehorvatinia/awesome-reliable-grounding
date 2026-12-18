"""Compute all metrics from model outputs, retaining the image as the resampling unit."""
from collections import defaultdict,Counter
from pathlib import Path
from math import sqrt
import csv,json,itertools
import numpy as np
ROOT=Path(__file__).resolve().parent
def is_correct(r,threshold=.5):
    n=r['n_gt']
    return r['n_pred']==n and (n==0 or max(min(r['ious'][i][j] for i,j in enumerate(order)) for order in itertools.permutations(range(n)))>=threshold)
def wilson(k,n):
    z=1.959963984540054
    p=k/n; den=1+z*z/n
    mid=(p+z*z/(2*n))/den
    width=(z/den)*sqrt(p*(1-p)/n+z*z/(4*n*n))
    return [max(0,mid-width),min(1,mid+width)]
def evaluate(name,results):
    index=defaultdict(dict)
    for r in map(json.loads,open(ROOT/(name+'.jsonl'))):
        assert r['correct']==is_correct(r)
        assert r['condition'] not in index[r['image']]
        index[r['image']][r['condition']]=r
    assert len(index)==77 and all(len(x)==6 for x in index.values())
    rows=[index[i] for i in sorted(index)]
    def add(metric,v,unit='images'):
        v=np.array(v)
        k=int(v.sum()); n=v.size
        if v.ndim==1: low,high=wilson(k,n)
        else:
            vals=v.mean(axis=1)
            rng=np.random.default_rng(20261218)
            low,high=np.percentile(vals[rng.integers(0,len(vals),size=(10000,len(vals)))].mean(axis=1),[2.5,97.5])
        print(name,metric,k,n,f'{100*k/n:.1f} [{100*low:.1f}, {100*high:.1f}]')
        results.append([name,metric,unit,k,n,round(100*k/n,3),round(100*low,3),round(100*high,3)])
    for cond in ('left','right','dim_left','dim_right','absent','multi'): add(cond,[x[cond]['correct'] for x in rows])
    for t in [.5,.75]:
        add('both_correct@'+str(t),[is_correct(x['left'],t) and is_correct(x['right'],t) for x in rows])
    add('T_acc_multi',[x['multi']['n_pred']>0 for x in rows])
    add('both_dim_correct',[x['dim_left']['correct'] and x['dim_right']['correct'] for x in rows])
    add('clean_accept',[[x[c]['n_pred']>0 for c in ('left','right')] for x in rows],'queries')
    c=np.array([[x[i]['correct'] for i in ('left','right')] for x in rows],dtype=int)
    d=np.array([[x[i]['correct'] for i in ('dim_left','dim_right')] for x in rows],dtype=int)
    for metric,v in [('clean',c),('dim',d),('clean_minus_dim',c-d),('correctness_flip',c!=d),('lost',(c==1)&(d==0)),('gained',(c==0)&(d==1))]:add(metric,v,'queries')
    print(name,'right only',sum(x['right']['correct'] and not x['left']['correct'] for x in rows),'left only',sum(x['left']['correct'] and not x['right']['correct'] for x in rows))
    return [(i,cond,x[cond]['query']) for i,x in sorted(index.items()) for cond in sorted(x)]
if __name__=='__main__':
    results=[]
    for name in ('dino','sam3'):
        if not (ROOT/(name+'.jsonl')).is_file() or sum(1 for l in open(ROOT/(name+'.jsonl')))<462: print('Pending',name);continue
        runs=evaluate(name,results)
        if name=='dino': first=runs
        else: assert runs==first
    with open(ROOT/'metrics.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n');w.writerow(['model','measure','unit','count_or_net_difference','total','percent','lower_95','upper_95']);w.writerows(results)
