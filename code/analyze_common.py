def gst(s,r=5): return (s*r+50)//100
def passes(v,m):
    if len(v)!=m or any(x is None for x in v): return False
    items,s,t,T=v[:-3],v[-3],v[-2],v[-1]
    return sum(items)==s and gst(s)==t and s+t==T
