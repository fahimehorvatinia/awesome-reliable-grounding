import re
def norm(t):
 return re.sub(r'[^a-z0-9]','',t.lower())
def pick_db(t):
 return bool(re.search(r'\b(?:attack\w*|backdoor\w*|calibrat\w*|conformal\w*|missing|degrad\w*|corrupt\w*|conflict\w*|dropout|perturb\w*|selective|abstain\w*|abstention\w*|rejection\w*|blind|audit|audits|auditing|audited|shortcut\w*|scene-verified|reliabil\w*|no-target|absent|counterfactual|adversarial|activation patching|causal tracing|causal interpret\w*|causal analys\w*|causal mediat\w*|causal explain\w*|probe verification|proposal verification|inconsisten\w*|unanswerable|negative quer\w*|bias audit|audits|auditing|audited|sensor-adaptive|label noise|annotation error\w*|out-of-distribution|out-of-domain|test-time noise|corruption\w*|noisy input\w*|language-only|query-insensitiv\w*|visual perturbation\w*|robust spatio-temporal|robustness under|robustness of)\b',t,re.I))
def pick_ieee(t):
 return bool(re.search(r'\b(?:missing (?:modalit\w*|sensor\w*|input\w*|colour|color|depth)|sensor dropout|modality dropout|partial scan\w*|sensor failure\w*|conflict\w* (?:modalit\w*|cue\w*)|modality conflict\w*|calibration error|selective prediction|conformal prediction|risk.coverage|selective (?:3d visual )?grounding|backdoor attack\w*|adversarial attack\w*|video corruption\w*|video degradation\w*|corruption benchmark\w*|label noise|blind baseline\w*|language.only baseline\w*|annotation error\w*|causal tracing|activation patching|causal intervention\w*)\b',t,re.I))
def inv(w):
 return ' '.join(x for y,x in sorted((k,x) for x,ks in (w.get('abstract_inverted_index') or {}).items() for k in ks))
