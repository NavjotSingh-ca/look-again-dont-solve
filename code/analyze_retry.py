import json, numpy as np
from analyze_common import passes
main={(r['seed'],r['level']):r for r in map(json.loads,open('sub.jsonl'))}
rt=[json.loads(l) for l in open('retry.jsonl')]
def summarize(filter_lv=None):
    M={k:v for k,v in main.items() if filter_lv in (None,k[1])}
    clean=[r for r in M.values() if passes(r['got'],len(r['truth']))]
    acc=len(clean); wr=sum(r['got']!=r['truth'] for r in clean); first=(acc,wr); tried=0; ra=rw=0
    for o in rt:
        k=(o['seed'],o['level'])
        if k not in M: continue
        tried+=1
        for g in o['reads'].values():
            tr=M[k]['truth']
            if passes(g,len(tr)): ra+=1; rw+=g!=tr; break
    return dict(images=len(M),first_accept=first[0],first_wrong=first[1],retried=tried,rescued=ra,rescued_wrong=rw)
res={str(l):summarize(l) for l in (1,2,3,4,None)}
res['reproduced']=[sum(o['reproduced'] for o in rt),len(rt)]
print(json.dumps(res)); json.dump(res,open('retry_results.json','w'))
