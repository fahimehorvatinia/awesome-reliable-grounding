"""Create a deterministic contrast set from RefCOCO and gRefCOCO validation data."""
import os,re,json,hashlib,itertools
from pathlib import Path
from collections import defaultdict,Counter
from itertools import permutations
BASE=Path(__file__).resolve().parent
REF=Path(os.getenv("REF_FILE",Path.home()/".cache/huggingface/hub/datasets--PaDT-MLLM--RefCOCO/snapshots/63c2c228081b35e6023f903e1adbebbacc09d0a2/refcoco_val.json"))
G=Path(os.environ['GREF'])
def choose():
    refs=defaultdict(list);grefs=defaultdict(list)
    with open(REF) as f:
        for line,r in enumerate(map(json.loads,f),1):
            if r["task"]=="refering" and len(r["objects"])==1:
                o=r["objects"][0]
                refs[r["id"]].append((o["label"].strip().lower(),o["bbox"],line))
    for r in json.load(open(G/"grefs(unc).json")):
        if r["split"]=="val": grefs[r["image_id"]].append(r)
    print("RefCOCO val images",len(refs),"; gRefCOCO val images",len(grefs))
    eligible=[]
    for iid,rs in sorted(refs.items()):
        pairs=[]
        for (l,lb,li),(r,rb,ri) in permutations(rs,2):
            if len(re.findall(r"\bleft\b",l))!=1 or "right" in l or re.sub(r"\bleft\b","right",l)!=r: continue
            if lb[2] > rb[0]: continue   # disjoint x extents, in the queried order
            pairs.append((l,r,li,ri))
        if pairs:
            l,r,li,ri=min(pairs)
            eligible.append(dict(image=iid,left=l,right=r,li=li,ri=ri))
    print("RefCOCO pairs",len(eligible))
    # Two ground-truth instances and one absent-target expression in the same image.
    probes=[]
    for iid,rs in sorted(grefs.items()):
        neg=[r for r in rs if r["no_target"]]
        multi=[r for r in rs if not r["no_target"] and len(set(r["ann_id"]))==len(r["ann_id"])==2]
        if neg and multi: probes.append(dict(image=iid,absent=min(r["ref_id"] for r in neg),multi=min(r["ref_id"] for r in multi)))
    print("gRefCOCO probes",len(probes))
    return eligible,probes
if __name__=="__main__":
    eligible,probes=choose()
    print("File hashes",[(x.name,hashlib.sha256(x.read_bytes()).hexdigest()) for x in [REF,G/"grefs(unc).json",G/"instances.json"]])
    print(eligible[:15])
    print("Missing",sum(not (G / 'images/train2014'/('COCO_train2014_%012d.jpg'%r['image'])).exists() for r in eligible))
