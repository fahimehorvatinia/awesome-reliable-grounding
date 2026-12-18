"""Reproduce revised coding, the audit tables and sensitivity results. Python 3.9+, standard library."""
from pathlib import Path
import csv, json, random, re, sys, copy, math
from collections import Counter
from decisions import SUPPORT, HCHANGE, HKEEP, apply, C, V, S, T, U
P = Path(__file__).resolve().parent
G,H,E='G_conditions','H_verification','E_paradigm'
FIELDS=['A_query','B_target','C_referent','D_output',E,'F_supervision',G,H]
GVALS=['nominal','missing modality','degraded/noisy modality','conflicting modalities','ambiguity/distractors','absent target/false premise','multi-target','domain/sensor shift','novel categories/compositions','adversarial','long-horizon drift']
HVALS=['none','existence/abstention head',U,'cycle/REG consistency',C,S,V,T,'interactive clarification']
CHECK={C,S,V,'cycle/REG consistency'}
def load(path):
    rows=[json.loads(s) for s in (P/path).read_text(encoding='utf-8').splitlines() if s.strip()]
    db={x['key']:x for x in rows}
    assert len(rows)==len(db),path
    return db
def dump(path,rows):
    (P/path).write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in rows),encoding='utf-8')
def table(path,head,rows):
    with (P/path).open('w',newline='',encoding='utf-8') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(head)
        w.writerows(rows)
def asstr(a):
    return '; '.join(a) if isinstance(a,list) else a
def method(x):
    return bool(re.match(r'^E[1-9](?: |$)',x[E]))
def low(a):
    return set(v.strip().lower().replace(' / ','/').replace('calibrated confidence',U) for v in a or [])
def codes(x,f):
    a=x[f]
    if f==E:
        return {a.strip().split()[0].lower()} if re.match(r'^E[1-9]',a) else {a.strip().lower()}
    return low(a)
def stat(pairs):
    n=len(pairs)
    observed=sum(x==y for x,y in pairs)
    c1=Counter(x for x,y in pairs)
    c2=Counter(y for x,y in pairs)
    exp=sum(c1[k]*c2[k] for k in c1)
    return [n,observed,round(observed/n,6),round((n*observed-exp)/(n*n-exp),6) if n*n!=exp else 'undefined']
def matrix(pairs):
    return [sum(x==a and y==b for x,y in pairs) for a,b in [(1,1),(1,0),(0,1),(0,0)]]+stat(pairs)
def metrics(a,b,keys,fields,tag):
    summary=[]; detail=[]
    for f,vals in fields.items():
        sets=[(codes(a[k],f),codes(b[k],f)) for k in keys]
        exact=sum(x==y for x,y in sets)
        jaccard=sum(len(x & y)/len(x | y) if x | y else 1 for x,y in sets)/len(keys)
        if f==E:
            po=stat([(tuple(x),tuple(y)) for x,y in sets])
        else:
            assert all((x|y)<=set(vals) for x,y in sets),(tag,f,set.union(*(x|y for x,y in sets))-set(vals))
            po=stat([(v in x,v in y) for x,y in sets for v in vals])
            for v in vals:
                detail.append([tag,f,v]+matrix([(v in x,v in y) for x,y in sets]))
        summary.append([tag,f,len(keys),exact,round(jaccard,6) if f!=E else '',*po])
        if f==G:
            summary.append([tag,'G excluding nominal',len(keys),exact,'',*stat([(v in x,v in y) for x,y in sets for v in vals if v!='nominal'])])
    return summary,detail
def report():
    original=load('inputs/literature_db.jsonl')
    revised=copy.deepcopy(original)
    apply(revised.values())
    assert len(revised)==373
    for x in revised.values():
        assert set(x[G])<=set(GVALS) and set(x[H])<=set(HVALS)
        for f,z in ((G,'nominal'),(H,'none')):
            assert x[f] and (z not in x[f] or len(x[f])==1) and len(set(x[f]))==len(x[f])
        assert not method(x) or x['D_output']
    dump('literature_db.jsonl',revised.values())
    db=load('literature_db.jsonl')
    # Preserve the extracted version and value. Two status changes concern the work, not the extraction.
    with (P/'inputs/benchmark_values.csv').open(encoding='utf-8') as src:
        benchmarks=list(csv.DictReader(src))
    for row in benchmarks:
        if row['key'] in ('wang2026seeing','chen2026knowledge'):
            row['venue']=db[row['key']]['venue']
            row['status']=db[row['key']]['status']
    table('benchmark_values.csv',list(benchmarks[0]),(list(row.values()) for row in benchmarks))
    rate=re.compile(r'^N-acc\.?$|^T-acc$|^Rejection Acc\.|^TNR \(N-acc\)$|^Acc \(zero-target')
    chosen=[(j,x) for j,x in enumerate(benchmarks,1) if rate.search(x['metric'])]
    assert (len(chosen),len({x['key'] for j,x in chosen}))==(25,12)
    table('explicit_decision_rates.csv',['data_row_1_based',*list(benchmarks[0])],([j,*x.values()] for j,x in chosen))
    fields=['key','title','authors','year','venue','status','doi','url','task']+FIELDS+['architecture','foundation_models','mechanism','objective','robustness_tests','limitations','code_url','dataset_url']
    table('literature_db.csv',fields,([asstr(x[f]) for f in fields] for x in db.values()))
    vocab={f:sorted(set.union(*(codes(x,f) for x in db.values()))) for f in FIELDS}
    table('facet_counts.csv',['facet','value','count'],([f,v,n] for f in FIELDS for v,n in sorted(Counter(v for x in db.values() for v in codes(x,f)).items(),key=lambda t:(-t[1],t[0]))))
    before=load('icr/first_pass.jsonl'); after=load('icr/recode.jsonl')
    assert len(before)==40 and before.keys()==after.keys()
    full=load('fulltext_audit/recoding.jsonl')
    fta={k:{G:x['G'],H:x['H']} for k,x in full.items() if x['H'] and x['G']}
    assert len(full)==60 and len(fta)==59 and not full.keys() & before.keys()
    rng=random.Random(20261120)
    selected=[]
    for none,n in [(True,40),(False,20)]:
        pool=sorted(k for k,x in original.items() if method(x) and k not in before and (x[H]==['none'])==none)
        selected+=rng.sample(pool,n)
    assert set(selected)==set(full)
    audit2=[k for k in fta if method(db[k])]
    oldmeth=[k for k in before if k in original and method(original[k])]
    newmeth=[k for k in oldmeth if method(db[k])]
    head=['sample','facet','label','both_yes','first_only_loss','second_only_gain','both_no','decisions','agreements','observed_agreement','cohen_kappa']
    summ=[]; det=[]
    for tag,a,b,keys,vars_ in [('v1.0 original',before,after,list(before),vocab),('v1.1 full-text',original,fta,list(fta),{G:GVALS,H:[s.lower() for s in HVALS]}),('v1.1 retained methods',original,fta,audit2,{G:GVALS,H:[s.lower() for s in HVALS]})]:
        s,t=metrics(a,b,keys,vars_,tag)
        summ.extend(s);det.extend(t)
    table('agreement_by_label.csv',head,det)
    table('agreement_summary.csv',['sample','facet','papers','exact_set_agreements','mean_Jaccard','decisions','agreements','observed_agreement','cohen_kappa'],summ)
    binary=[]
    for tag,a,b,keys in [('v1.0 original methods',before,after,oldmeth),('v1.0 retained methods',before,after,newmeth),('v1.1 full-text',original,fta,list(fta)),('v1.1 retained methods',original,fta,audit2)]:
        binary.append([tag,'H','none']+matrix([('none' in codes(a[k],H),'none' in codes(b[k],H)) for k in keys]))
    table('H_binary.csv',head,binary)
    table('corrections/eligibility.csv',['key','former_E','current_E','former_D','current_D','locator','eligibility_rationale','source'],([k,original[k][E],db[k][E],asstr(original[k]['D_output']),asstr(db[k]['D_output']),v[0],v[1],db[k]['url']] for k,v in SUPPORT.items()))
    table('corrections/H_review.csv',['key','original_H','revised_H','locator','rationale','source'],([k,asstr(original[k][H]),asstr(db[k][H]),v[-2],v[-1],db[k]['url']] for k,v in {**HCHANGE,**HKEEP}.items()))
    raw=[json.loads(s) for s in (P/'corrections/corrections.jsonl').read_text().splitlines()]
    table('corrections/v1.1_rule_log.csv',['key','inside_original_40','field','before','after','reason'],([x['key'],int(x['key'] in before),x['field'],asstr(x['old']),asstr(x['new']),x['reason']] for x in raw if x['reason'].startswith('rule:')))
    dump('corrections/revision_changes.jsonl',({'key':k,'field':f,'old':original[k][f],'new':x[f]} for k,x in db.items() for f,v in x.items() if original[k][f]!=v))
    table('fulltext_audit/changes.csv',['key','retained_method','original_G','new_G','G_gained','G_lost','original_H','new_H','H_gained','H_lost','adjudicated_H'],([k,int(method(db[k])),*[v for f in (G,H) for v in [asstr(original[k][f]),asstr(fta[k][f]),asstr(sorted(codes(fta[k],f)-codes(original[k],f))),asstr(sorted(codes(original[k],f)-codes(fta[k],f)))]],asstr(db[k][H])] for k in fta))
    nominal=[k for k in fta if original[k][G]==['nominal']]
    table('fulltext_audit/G_sensitivity.csv',['G','original_373','gained_in_59','lost_in_59','if_59_substituted','nominal_stratum_20_now_positive','original_274','if_56_retained_substituted'],([v,n:=sum(v in x[G] for x in original.values()),p:=sum(v in fta[k][G] and v not in original[k][G] for k in fta),q:=sum(v not in fta[k][G] and v in original[k][G] for k in fta),n+p-q,sum(v in fta[k][G] for k in nominal),sum(v in x[G] for x in db.values() if method(x)),sum(v in fta.get(k,x)[G] for k,x in db.items() if method(x))] for v in GVALS))
    allmeth=[x for x in db.values() if method(x)]
    thresholds=[('historical',list(x for x in original.values() if method(x))),('remove 5 missing D',[x for x in original.values() if method(x) and x['D_output']]),('remove all 10 supporting',[x for x in original.values() if method(x) and x['key'] not in SUPPORT]),('revised',allmeth)]
    table('method_sensitivity.csv',['scope','method_n','H_none','none_percent','trace_only','any_explicit_check'],([label,len(xs),n:=sum(x[H]==['none'] for x in xs),round(n*100/len(xs),3),sum(x[H]==[T] for x in xs),sum(bool(set(x[H]) & CHECK) for x in xs)] for label,xs in thresholds))
    family={'Image':lambda x:'image' in x['B_target'] and 'non-speech sound' not in x['A_query'],'Video':lambda x:'silent video' in x['B_target'],'AV':lambda x:bool(low(x['B_target']) & {'audio-visual video','audio-only'} or 'non-speech sound' in x['A_query']),'3D':lambda x:bool(low(x['B_target']) & {'point cloud','rgb-d','radiance field/3dgs'}),'Other':lambda x:bool(low(x['B_target']) & {'remote sensing','medical','lidar/radar/thermal'})}
    mdc=set(GVALS[1:4])
    rows=[]
    for fam,fn in family.items():
        xs=[x for x in allmeth if fn(x)]
        rows.append([fam,len(xs),sum(x['year']>=2023 for x in xs),*[sum(x[E][1] in q for x in xs) for q in ['12','345','678','9']],sum(GVALS[5] in x[G] for x in xs),sum(bool(set(x[G])&mdc) for x in xs),sum(x[H]!=['none'] for x in xs),sum(x['year']>=2023 and x[E][1] in '678' for x in xs),sum(x[G]==['nominal'] for x in xs),sum(x[E][1]=='1' for x in xs)])
    table('method_families.csv',['family','n','since_2023','E1-2','E3-5','E6-8','E9','absent','missing_degraded_conflicting','any_H','E6-8_since_2023','nominal','E1'],rows)
    rows=[]
    for name,subset in [('all',list(db.values())),('methods',allmeth),('before_2020',[x for x in allmeth if x['year']<2020]),('since_2025',[x for x in allmeth if x['year']>=2025])]+[('E'+str(j),[x for x in allmeth if x[E][1]==str(j)]) for j in range(1,10)]:
        rows.append([name,len(subset),sum(x[G]==['nominal'] for x in subset),sum(x[H]!=['none'] for x in subset),*[sum(v in x[H] for x in subset) for v in HVALS]])
    table('H_by_scope.csv',['scope','n','nominal','any_H']+HVALS,rows)
    print('Verified',len(db),'records,',len(allmeth),'revised methods,',len(nominal),'nominal-only papers in the full-text comparison.')
if __name__=='__main__':
    report()
