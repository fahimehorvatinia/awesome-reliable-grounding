"""Verify that the unchanged-output control cannot pass both sides at IoU >= .5.

For disjoint targets with areas a and b and a single fixed prediction of area p,
both IoUs >= 1/2 require total intersection >= (2p+a+b)/3. This total cannot
exceed min(p,a+b). Therefore p=a+b, both intersections exhaust their targets
and each target has area p/2. Unequal target areas rule out simultaneous credit.
"""
from select_cases import REF,BASE,choose
import csv,json
from pycocotools import mask as mu
import numpy as np
with open(REF) as f:
    objs={i:x['objects'][0] for i,x in enumerate(map(json.loads,f),1)}
selected,_=choose()
def area(x): return (x[2]-x[0])*(x[3]-x[1])
rows=[]
for s in selected:
    a,b=objs[s['li']],objs[s['ri']]
    am,bm=(mu.decode(o['rle']).astype(bool) for o in (a,b))
    ab,bb=a['bbox'],b['bbox']
    gap=bb[0]-ab[2]
    assert gap>0 and area(ab)!=area(bb) and not np.logical_and(am,bm).any() and am.sum()!=bm.sum()
    rows.append((s['image'],s['li'],s['ri'],gap,area(ab),area(bb),am.sum(),bm.sum()))
with open(BASE/'target_separation.csv','w',newline='') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow(['image_id','left_line','right_line','normalised_horizontal_gap','left_relative_box_area','right_relative_box_area','left_mask_pixels','right_mask_pixels'])
    w.writerows(rows)
print(len(rows),'pairs passed all separation checks')
