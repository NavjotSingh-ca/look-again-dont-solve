# exhaustive check of P2: share of subtotals where (subtotal+d, total+d) still matches the printed tax
def gst(s,num,den): return (2*s*num+den)//(2*den)   # round half up
RATES={"5% (AB, NT, NU, YT)":(5,100),"11%":(11,100),"12%":(12,100),"13% (ON)":(13,100),"14.975% (QC)":(14975,100000),"15%":(15,100)}
for name,(n,d) in RATES.items():
    r=n/d; S=range(100000,300000)
    row=[]
    for k in (1,2,5,9,10,20,30):
        frac=sum(gst(s+k,n,d)==gst(s,n,d) for s in S)/len(S)
        row.append((k,round(frac,4),round(max(0,1-r*k),4)))
    print(name,"blind width",round(1/r,2),row)
