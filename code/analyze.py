import json, random, re, sys, collections, numpy as np
from ocr import FONTS, gst, receipt, render, LEVELS
rows=[json.loads(l) for l in open(sys.argv[1])]
def checks(v, n):
    items,s,t,tot=v[:n],v[n],v[n+1],v[n+2]
    A = s+t==tot; B = A and gst(s)==t; C = B and sum(items)==s
    return A,B,C
out={}
for lv in LEVELS:
    R=[r for r in rows if r['level']==lv]
    nf=nerr=0; c=collections.Counter()
    flags=[]   # per receipt: (wrong, silentC, silentB, silentA)
    for r in R:
        tr,g=r['truth'],r['got']; n=len(tr)-3
        if len(g)!=len(tr) or any(x is None for x in g):
            c['unparsed']+=1; flags.append((1,0,0,0)); c['wrong_any']+=1; continue
        k=sum(a!=b for a,b in zip(tr,g)); nf+=len(tr); nerr+=k
        A,B,C=checks(g,n); w=k>0
        c['wrong_any']+=w; c[f'k{min(k,3)}']+=1
        flags.append((int(w),int(w and C),int(w and B),int(w and A)))
        if w and C:
            c['silentC_total_wrong']+= g[-1]!=tr[-1]
            c[f'silentC_k{min(k,4)}']+=1
            d=[i for i,(a,b) in enumerate(zip(tr,g)) if a!=b]
            c['silentC_pattern_'+('items_only' if max(d)<n else 'summary_only' if min(d)>=n else 'mixed')]+=1
        if C and not w: c['clean_accept']+=1
        if k==1 and C: c['VIOLATION_P1']+=1
    F=np.array(flags); N=len(F); rng=np.random.default_rng(1)
    boot=[]
    for _ in range(4000):
        S=F[rng.integers(0,N,N)].sum(0); boot.append(S[1:]/max(S[0],1))
    boot=np.array(boot); tot=F.sum(0)
    out[lv]=dict(N=N,fields=nf,field_err=nerr/max(nf,1),wrong=int(tot[0]),
      silent={k:[int(tot[i]),float(tot[i]/max(tot[0],1)),float(np.percentile(boot[:,i-1],2.5)),float(np.percentile(boot[:,i-1],97.5))] for k,i in (('C',1),('B',2),('A',3))},
      counts=dict(c))
print(json.dumps(out,indent=1))
json.dump(out,open('results.json','w'))
