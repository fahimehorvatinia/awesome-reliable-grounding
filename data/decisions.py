SUPPORT={
'padhi2025calibrating':('Sec. 3–4, Fig. 3','The grounding score calibrates the correctness of a VQA response. No evaluated location is recorded.'),
'chen2025adaptvis':('Experiments and Appendix, additional QA benchmarks','Attention steering is evaluated by spatial-relation and QA accuracy. The attention map is internal.'),
'pipoli2025missrag':('Experiments, missing-modality benchmark','QA, captioning and sentiment are scored. No evaluated location is recorded.'),
'zhang2025mmmc':('Evaluation of multimodal conflict','Response hallucination and answer quality are scored. No evaluated location is recorded.'),
'liu2025reducing':('Experiments, CHAIR and POPE','Steering is evaluated on caption hallucination and answers. No evaluated location is recorded.'),
'kirillov2023sam':('Sec. 7.5, Fig. 12','The benchmarked same-image prompts fail C3. The modified text-to-mask variant is a qualitative proof of concept.'),
'ravi2025sam2':('Sec. 3, Fig. 1','Clicks, boxes and masks are on the target image or video. Tracking within this signal supplies no separate query instance under C3.'),
'chen2024spatialvlm':('Experiments, Tables 3–4','Spatial predicate answers and numerical distances do not locate the referent.'),
'cheng2024spatialrgpt':('SpatialRGPT-Bench and evaluation appendix','Regions are inputs. Success and relative error score answers about spatial relations.'),
'luo2025thinking':('Secs. 3–4 and Appendix E','A judge scores verbal evidence during training. Video QA and reasoning accuracy do not establish a scored location.')}
E='existence/abstention head';T='traceable evidence';U='confidence/uncertainty';S='self-verification/re-grounding';V='external verifier';I='interactive clarification';C='temporal/cross-view consistency';N='none'
HCHANGE={
'wu2023onlinerefer':([N],'Sec. 3.2','Queries initialise the next frame. Propagation does not check a prediction.'),
'hu2023beyond':([N],'Sec. 3.3, Eq. 8, ablation of Lsim','Training recovers an erased phrase from intermediate features. Rejection is scored by an all-background mask, without a distinct gate.'),
'liu2022exploiting':([N],'Sec. 3.3.2','Equivariance is a representation-learning loss.'),
'chen2022d3net':([N],'Secs. 3.3–3.4','The listener rewards the speaker during training. At inference the listener localises without a reverse check.'),
'mao2016generation':([N],'Sec. 4.2 and semi-supervised training','Comprehension ranks proposals. The reverse check filters generated training data or evaluates generated descriptions.'),
'guo2025audiovisual':([N],'Sec. 4 and Appendix C','The tracker predicts masks. Hungarian matching is used for supervision and scoring. Inference retains masks by a fixed score threshold.'),
'wu2026gcot':([T],'Evaluation metrics, Table 1','Consistency is a benchmark metric. The scored reasoning trace preserves the evidence code.'),
'luo2025thinking':([N],'Appendix E','A verbal evidence reward during training does not supply an indexed test-time trace.'),
'jiang2025detect':([E],'Sec. 2.3','The COORDS field can explicitly return None. HumanRef rejection is excluded at evaluation.'),
'choudhary2024talk2bev':([T],'Sec. III.B, Fig. 6, Sec. IV.B, Table III','Object IDs in operator calls provide evidence. Query feasibility is distinct from absence. The scored set of map objects satisfies C2.'),
'liu2025robust':([U],'Sec. 3.3, Eqs. 10–11','Evidential uncertainty reweights pixel predictions.'),
'meng2026openo3':([T,S],'Appendix A.10, Table 13','An optional second pass rechecks grounded evidence for voting. The relevance rating is not a probability of correct localisation.'),
'carion2026sam3':([E,S,C],'Sec. 3 and Appendix C.3','The tracker suppresses masklets on the basis of consistency with detections over a temporal window.'),
'liu2024bavs':([N],'Sec. III.D','Audio tags provide the query representation for matching. This is the selection step itself.'),
'zhang2026surrogate':([U,I,V],'Secs. 3, 4.1 and 5.1','A separate surrogate scores the correctness of a black-box prediction.'),
'lee2026multiagent':([E,S,T],'Sec. 2.3','The system rechecks its selection with cited frames and a no-target verdict. The same agents take part in selection.'),
'ma2024groma':([N],'Sec. 3.3','Region tokens encode the final grounding output. This alone does not constitute intermediate evidence.'),
'qian2025reasoning':([E],'Appendices D–E','Omission of SEG after a false premise gates the mask. Internal prompts are not exposed as evidence.'),
'ying2025omniavs':([N],'Sec. 4 and Fig. 6c','A qualitative negative response alone does not establish a systematic existence gate or trace.')}
HKEEP={
'zhang2025mmmc':('Conflict experiments','Free-text correction of a premise does not establish a grounding existence gate.'),
'shao2024visual':('Sec. 4, Fig. 3','The intermediate box is available for inspection. Cropping for a downstream answer does not validate the box.'),
'abrini2026clue':('Fig. 4 and Algorithm 1','An ambiguity gate triggers a question without deciding that a referent is absent.'),
'liu2024matcher':('Sec. 3.2','Forward matches are filtered by reverse projection onto the reference mask.'),
'li2023robust':('Secs. 3–4, Fig. 2','The reconstructed expression participates in a positive/negative decision at inference.'),
'kim2026zoom':('Sec. 3, Proposition 1','Second-step crop coordinates are compared with the initial location to estimate error.'),
'cuttano2025samwise':('Sec. 3.4 and conditional memory encoder','The conditional encoder compares a tracked mask with a memory-free prediction and can correct the memory.'),
'xu2024vlmgrounder':('Multi-view joint estimation','Matched point clouds are filtered against the anchor by Chamfer distance.'),
'unal2024four':('Multi-view ensembling','Pairwise mask IoU is used to select a consensus candidate and reject inconsistent masks.'),
'jung2025consistency':('Consistency probes','Shifted-clip and verification probes check the original prediction. This is a diagnostic analysis.')}
def apply(r):
 for x in r:
  k=x['key']
  if k in SUPPORT: x['E_paradigm']='supporting'
  if k in ['chen2024spatialvlm','cheng2024spatialrgpt','luo2025thinking','halacheva2026p3vlm','sung2025avhbench']: x['D_output']=[]
  x['H_verification']=[U if v=='calibrated confidence' else v for v in x['H_verification']]
  if k in HCHANGE: x['H_verification']=HCHANGE[k][0]
  if k=='wang2026seeing':
   x.update(status='peer-reviewed',venue='EMNLP 2026',doi='10.18653/2026.emnlp-main.488',url='https://aclanthology.org/2026.emnlp-main.488/',bib_source='ACL Anthology 2026.emnlp-main.488',verified_via='ACL Anthology, pp. 11212–11240, Appendix B',metrics=['task accuracy vs. human baseline','ECE for correct final item selection in an indexed grid, 10 bins'])
  if k=='chen2026knowledge':
   x.update(status='peer-reviewed',venue='ICME 2026',doi='10.1109/ICME66108.2026.11791562',url='https://doi.org/10.1109/ICME66108.2026.11791562',bib_source='DBLP conf/icmcs/ChenLH26',verified_via='DBLP https://dblp.org/rec/conf/icmcs/ChenLH26 and Crossref, ICME 2026, pp. 1–6')
   x['notes']=x['notes'].replace('Cite as preprint unless the ICME 2026 IEEE version appears. ', '')
