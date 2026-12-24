import json, sys
from analyze_common import passes, gst
def one_typo(a,b):
    a,b=str(a),str(b)
    if a==b: return False
    if len(a)==len(b):
        d=[i for i in range(len(a)) if a[i]!=b[i]]
        return len(d)==1 or (len(d)==2 and d[1]==d[0]+1 and a[d[0]]==b[d[1]] and a[d[1]]==b[d[0]])
    if abs(len(a)-len(b))!=1: return False
    a,b=sorted((a,b),key=len)
    return any(b[:i]+b[i+1:]==a for i in range(len(b)))
def candidates(g):
    """every single-field change that makes all rules pass"""
    m=len(g); n=m-3; s,t=g[n],g[n+1]
    vals={i:s-(sum(g[:n])-g[i]) for i in range(n)}
    vals[n]=sum(g[:n]); vals[n+1]=gst(s); vals[n+2]=s+t
    out=[]
    for i,v in vals.items():
        if v>0 and v!=g[i]:
            h=list(g); h[i]=v
            if passes(h,m): out.append((i,v,h))
    return out
if __name__=="__main__":
    rows=[json.loads(l) for l in open(sys.argv[1])]
    res={}
    for lv in (1,2,3,4,"all"):
        R=[r for r in rows if lv in ("all",r['level'])]
        fail=[r for r in R if len(r['got'])==len(r['truth']) and None not in r['got'] and not passes(r['got'],len(r['truth']))]
        x={"failed_parsed":len(fail)}
        for name in ("unique_typo","smallest_change"):
            done=ok=0
            for r in fail:
                g=r['got']; c=candidates(g)
                if name=="unique_typo":
                    c=[k for k in c if one_typo(g[k[0]],k[1])]
                    if len(c)!=1: continue
                else:
                    if not c: continue
                    c=[min(c,key=lambda k:(abs(k[1]-g[k[0]]),k[0]))]
                done+=1; ok+=c[0][2]==r['truth']
            x[name]={"repaired":done,"wrong":done-ok}
        res[lv]=x
    print(json.dumps(res)); json.dump(res,open("repair.json","w"))
