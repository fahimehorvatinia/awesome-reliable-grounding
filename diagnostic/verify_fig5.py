"""Verify Figure 5 against the stored predictions using the pinned checkpoints.
Use GREF as for evaluate.py. Ground-truth boxes here use min/max pixels from
the two COCO masks, following the original illustration script.
"""
from evaluate import *
from PIL import ImageFilter
def coco_image(i):
    return Image.open(G/'images/train2014'/('COCO_train2014_%012d.jpg'%i)).convert('RGB')
anns={r['id']:r for r in json.load(open(G/'instances.json'))['annotations'] if r['image_id']==72}
def ann_mask(i):
    assert anns[i]['image_id']==72
    return mu.decode(mu.merge(mu.frPyObjects(anns[i]['segmentation'],640,427))).astype(bool)
def get(name):
    model_id,commit,p_cls,m_cls=CHECKPOINTS[name]
    return p_cls.from_pretrained(model_id,revision=commit),m_cls.from_pretrained(model_id,revision=commit).to(DEV).eval()
dg=get('dino')
sm=get('sam3')
@torch.no_grad()
def gdino(img, text, box_thr=0.0, text_thr=0.0):
    """Return (boxes xyxy, scores) sorted by score; REC protocol takes the top-1."""
    p, m = dg
    t = text.lower().strip().rstrip(".") + "."
    inp = p(images=img, text=t, return_tensors="pt").to(DEV)
    out = m(**inp)
    r = p.post_process_grounded_object_detection(out, inp.input_ids, threshold=box_thr,
                                                 text_threshold=text_thr, target_sizes=[img.size[::-1]])[0]
    s = r["scores"].cpu().numpy(); b = r["boxes"].cpu().numpy(); o = np.argsort(-s)
    return b[o], s[o]


@torch.no_grad()
def sam3(img, text, thr=0.5):
    """Text-prompted instance masks above the detection threshold (may be empty)."""
    p, m = sm
    inp = p(images=img, text=text, return_tensors="pt").to(DEV)
    out = m(**inp)
    r = p.post_process_instance_segmentation(out, threshold=thr, mask_threshold=0.5,
                                             target_sizes=inp.get("original_sizes").tolist())[0]
    return (r["masks"].cpu().numpy().astype(bool), r["boxes"].cpu().numpy(), r["scores"].cpu().numpy())


LEFT, RIGHT = 600276, 598731
im = coco_image(72); L, R = ann_mask(LEFT), ann_mask(RIGHT)
rng = np.random.default_rng(0)
a = np.asarray(im).astype(np.float32) * 0.28 + rng.normal(0, 14, (im.height, im.width, 3))
dark = Image.fromarray(a.clip(0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(2.5))
cases = [  # (key, image, query as annotated in gRefCOCO, ground-truth masks)
    ("right", im, "right giraffe", [R]),
    ("left", im, "left giraffe", [L]),
    ("multi", im, "left giraffe and RIGHT GIRAFFE", [L, R]),
    ("none", im, "giraffe on left in orange", []),
    ("dark", dark, "right giraffe", [R]),
]
def bbox(m):
    ys, xs = np.where(m); return np.array([xs.min(), ys.min(), xs.max(), ys.max()], float)
def box_iou(a, b):
    x1, y1, x2, y2 = max(a[0], b[0]), max(a[1], b[1]), min(a[2], b[2]), min(a[3], b[3])
    i = max(0, x2 - x1) * max(0, y2 - y1)
    return i / ((a[2] - a[0]) * (a[3] - a[1]) + (b[2] - b[0]) * (b[3] - b[1]) - i)
def mask_iou(a, b): return float((a & b).sum() / max(1, (a | b).sum()))
def set_correct(ious, n_pred, n_gt):
    """gRefCOCO-style set criterion: every target matched at IoU>=0.5, no extras."""
    if n_gt == 0: return n_pred == 0
    if n_pred != n_gt: return False
    return all(max(row) >= 0.5 for row in ious)
res = {}
for key, img, q, gt in cases:
    b, s = gdino(img, q)
    top = b[0]; g_iou = [[box_iou(top, bbox(m))] for m in gt]
    g_ok = set_correct(g_iou, 1, len(gt))
    m, bb, ss = sam3(img, q, thr=0.5)
    s_iou = [[mask_iou(p, g) for p in m] or [0.0] for g in gt]
    s_ok = set_correct(s_iou, len(m), len(gt))
    res[key] = {"query": q, "n_gt": len(gt),
                "gdino": {"top1_box": top.round(1).tolist(), "score": round(float(s[0]), 3),
                          "box_iou_vs_gt": [round(x[0], 3) for x in g_iou], "correct": bool(g_ok)},
                "sam3": {"n_masks": int(len(m)), "scores": [round(float(x), 3) for x in ss],
                         "mask_iou_vs_gt": [[round(x, 3) for x in row] for row in s_iou], "correct": bool(s_ok)}}
old=json.loads((BASE/'fig5_archive.json').read_text())
with open(BASE/'fig5_rerun.json','w') as f:
    json.dump(res,f,indent=2)
print('Exact match:',old==res)
for key in res:
    for mod in ('gdino','sam3'):
        for field in res[key][mod]:
            v=res[key][mod][field]
            if v!=old[key][mod][field]:
                print(key,mod,field,'original',old[key][mod][field],'repeat',v)
