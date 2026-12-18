"""Deterministic probes of P1–P4. Run once per model, then run summarise.py."""
import os
os.environ.setdefault("HF_HUB_OFFLINE","1")
os.environ.setdefault("TOKENIZERS_PARALLELISM","false")
from select_cases import BASE,G,REF,choose
from PIL import Image, __version__ as pil_version
import numpy as np
import sys, json, itertools, time, torch, transformers
from pycocotools import mask as mu
from transformers import AutoProcessor,GroundingDinoForObjectDetection,Sam3Model,Sam3Processor
torch.set_num_threads(4)
torch.manual_seed(0)
DEV='cuda' if torch.cuda.is_available() else 'cpu'
CHECKPOINTS={
 'dino':('IDEA-Research/grounding-dino-tiny','a2bb814dd30d776dcf7e30523b00659f4f141c71',AutoProcessor,GroundingDinoForObjectDetection),
 'sam3':('facebook/sam3','3c879f39826c281e95690f02c7821c4de09afae7',Sam3Processor,Sam3Model)}
def groundtruth():
    pairs,probes=choose()
    probe_by_id={r['image']:r for r in probes}
    source={i:r['objects'][0] for i,r in enumerate(map(json.loads,open(REF)),1)}
    gref={r['ref_id']:r for r in json.load(open(G/'grefs(unc).json')) if r['split']=='val'}
    anns={r['id']:r for r in json.load(open(G/'instances.json'))['annotations']}
    for pair in pairs:
        iid=pair['image']
        x=Image.open(G/'images/train2014'/('COCO_train2014_%012d.jpg'%iid)).convert('RGB')
        dark=Image.fromarray((np.asarray(x,dtype=np.uint16)*3//5).astype('uint8'))
        w,h=x.size
        for side in ('left','right'):
            line=pair[side[0]+'i']
            a=source[line]
            m=mu.decode(a['rle']).astype(bool)
            assert m.shape==(h,w)
            b=np.array(a['bbox'])*np.array([w,h,w,h])
            for cond,img in [(side,x),('dim_'+side,dark)]:
                yield iid,cond,'RefCOCO_line_'+str(line),img,pair[side],[m],[b]
        for cond in ('absent','multi'):
            refid=probe_by_id[iid][cond]; r=gref[refid]; assert r['image_id']==iid
            label=r['sentences'][0]['sent']
            masks=[];boxes=[]
            if cond=='multi':
                for aid in r['ann_id']:
                    a=anns[aid]
                    assert a['image_id']==iid
                    seg=a['segmentation']
                    if isinstance(seg,list): seg=mu.merge(mu.frPyObjects(seg,h,w))
                    elif isinstance(seg['counts'],list): seg=mu.frPyObjects(seg,h,w)
                    masks.append(mu.decode(seg).astype(bool))
                    x1,y1,bw,bh=a['bbox'];boxes.append([x1,y1,x1+bw,y1+bh])
            assert len(masks)==(2 if cond=='multi' else 0)
            yield iid,cond,'gRefCOCO_ref_'+str(refid),x,label,masks,boxes
def iou_box(a,b):
    i=max(0.,min(a[2],b[2])-max(a[0],b[0]))*max(0.,min(a[3],b[3])-max(a[1],b[1]))
    return float(i/((a[2]-a[0])*(a[3]-a[1])+(b[2]-b[0])*(b[3]-b[1])-i))
def iou_mask(a,b): return float((a&b).sum()/max(1,(a|b).sum()))
def exact(ious,n_pred,threshold=.5):
    return len(ious)==n_pred and any(all(ious[i][j]>=threshold for i,j in enumerate(order)) for order in itertools.permutations(range(n_pred)))
@torch.inference_mode()
def run(name):
    model_id,commit,p_cls,m_cls=CHECKPOINTS[name]
    p=p_cls.from_pretrained(model_id,revision=commit)
    m=m_cls.from_pretrained(model_id,revision=commit).to(DEV).eval()
    print(name,model_id,commit,torch.__version__,transformers.__version__,np.__version__,pil_version,DEV)
    out=BASE/(name+'.jsonl')
    if out.exists() and out.stat().st_size: raise ValueError("Move prior output before re-running: "+str(out))
    start=time.time()
    with open(out,'w') as f:
        for i,(iid,cond,src,x,query,gm,gb) in enumerate(groundtruth(),1):
            q=query.lower().strip().rstrip('.')+'.' if name=='dino' else query
            inp=p(images=x,text=q,return_tensors='pt').to(DEV)
            pred=m(**inp)
            if name=='dino':
                r=p.post_process_grounded_object_detection(pred,inp.input_ids,threshold=0.,text_threshold=0.,target_sizes=[x.size[::-1]])[0]
                j=r['scores'].argmax().item()
                boxes=r['boxes'][[j]].cpu().numpy().astype(float); scores=r['scores'][[j]].cpu().numpy()
                ious=[[iou_box(a,b) for a in boxes] for b in gb]
            else:
                r=p.post_process_instance_segmentation(pred,threshold=.5,mask_threshold=.5,target_sizes=inp['original_sizes'].tolist())[0]
                masks=r['masks'].cpu().numpy().astype(bool)
                boxes=r['boxes'].cpu().numpy().astype(float); scores=r['scores'].cpu().numpy()
                ious=[[iou_mask(a,b) for a in masks] for b in gm]
                assert len(masks)==len(scores)
            row=dict(image=iid,condition=cond,source=src,query=query,prompt=q,n_gt=len(gm),n_pred=len(scores),scores=scores.tolist(),boxes=boxes.tolist(),ious=ious,correct=exact(ious,len(scores)))
            f.write(json.dumps(row)+'\n'); f.flush()
            if i%30==0 or i==1:print(i,round(time.time()-start,1),row['condition'],row['n_pred'],flush=True)
if __name__=='__main__': run(sys.argv[1])
