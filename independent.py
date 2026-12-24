# P3 baseline: keep each level's per-digit error statistics, but hit every digit independently.
import json, random, difflib, collections
from analyze_common import passes, gst
rows=[json.loads(l) for l in open("main.jsonl")]
out={}
for lv in (1,2,3,4):
    R=[r for r in rows if r['level']==lv]
    conf=collections.defaultdict(collections.Counter); ins=0; nd=0; miss=0; nf=0; unp=0
    fieldsum=0
    for r in R:
        tr,g=r['truth'],r['got']
        if len(g)!=len(tr): unp+=1; continue
        for a,b in zip(tr,g):
            nf+=1
            if b is None: miss+=1; continue
            a,b=f"{a:03d}",f"{b:03d}"
            for op,i1,i2,j1,j2 in difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes():
                if op=='equal':
                    for c in a[i1:i2]: conf[c][c]+=1
                elif op=='replace' and i2-i1==j2-j1:
                    for c,d in zip(a[i1:i2],b[j1:j2]): conf[c][d]+=1
                elif op=='insert': ins+=j2-j1
                else:
                    for c in a[i1:i2]: conf[c]['']+=1
                    ins+=j2-j1
            nd+=len(a)
    tab={c:(list(v.keys()),list(v.values())) for c,v in conf.items()}
    rng=random.Random(lv); sil=wrong=0; hist=collections.Counter()
    for rep in range(40):
        for r in R:
            tr=r['truth']; g=[]
            for a in tr:
                s="".join(rng.choices(*tab[c])[0] for c in f"{a:03d}")
                if rng.random()<ins*1.0/nd*3:  # insertions, per field
                    i=rng.randrange(len(s)+1); s=s[:i]+rng.choice("0123456789")+s[i:]
                g.append(int(s) if s else None)
            if rng.random()<miss/nf*len(tr) or rng.random()<unp/len(R): g[0]=None
            k=g!=tr; wrong+=k; 
            if k and passes(g,len(tr)): sil+=1
    obs_k=collections.Counter()
    for r in R:
        if len(r['got'])==len(r['truth']) and None not in r['got']:
            obs_k[min(3,sum(a!=b for a,b in zip(r['truth'],r['got'])))]+=1
    out[lv]=dict(model_silent=sil,model_wrong=wrong,model_rate=sil/wrong,observed_multi=obs_k)
print(json.dumps(out)); json.dump(out,open("independent.json","w"))
