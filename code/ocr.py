import io, re, sys, json, random, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import pytesseract
FONTS=["/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",
       "/usr/share/fonts/truetype/liberation/LiberationMono-Regular.ttf",
       "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
       "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]
NAMES="LUMBER SCREWS PAINT TAPE GLOVES CAULK DRYWALL NAILS BLADE PRIMER HINGE VALVE CABLE BRUSH SEALANT ANCHOR".split()
LEVELS={1:(.72,.4,5,.90),2:(.62,.5,8,.85),3:(.57,.6,11,.80),4:(.52,.7,14,.75)} # scale,blur,noise,contrast
def gst(s,r=5): return (s*r+50)//100
def receipt(rng):
    n=rng.randint(2,8)
    items=[int(round(np.exp(rng.uniform(np.log(50),np.log(15000))))) for _ in range(n)]
    s=sum(items); t=gst(s)
    return items,s,t,s+t
def money(c): return f"{c//100}.{c%100:02d}"
def render(rec,rng,level):
    items,s,t,tot=rec
    f=ImageFont.truetype(rng.choice(FONTS),26)
    rows=[(rng.choice(NAMES),money(x)) for x in items]+[("SUBTOTAL",money(s)),("GST 5%",money(t)),("TOTAL",money(tot))]
    W,H=460,40*len(rows)+40
    im=Image.new("L",(W,H),255); d=ImageDraw.Draw(im)
    for i,(a,b) in enumerate(rows):
        y=20+40*i; d.text((20,y),a,font=f,fill=0); d.text((W-20,y),b,font=f,fill=0,anchor="ra")
    sc,bl,nz,ct=LEVELS[level]
    g=np.random.default_rng(rng.getrandbits(32))
    im=im.rotate(rng.uniform(-.6,.6),resample=Image.BICUBIC,fillcolor=255)
    im=im.resize((int(W*sc),int(H*sc)),Image.BILINEAR).filter(ImageFilter.GaussianBlur(bl*rng.uniform(.7,1.2)))
    a=np.asarray(im,np.float32); a=255-(255-a)*ct+g.normal(0,nz,a.shape)
    im=Image.fromarray(np.clip(a,0,255).astype(np.uint8))
    b=io.BytesIO(); im.save(b,"JPEG",quality=rng.randint(40,75))
    im=Image.open(b); im.load()
    return im.resize((W*2,H*2),Image.BICUBIC)
AMT=re.compile(r"(\d+)[.,](\d\d)\s*$")
def read(im):
    txt=pytesseract.image_to_string(im,config="--psm 6")
    out=[]
    for line in txt.splitlines():
        if not line.strip(): continue
        m=AMT.search(line.strip())
        out.append(int(m.group(1))*100+int(m.group(2)) if m else None)
    return out
def one(args):
    seed,level=args
    rng=random.Random(seed*10+level)
    rec=receipt(rng); items,s,t,tot=rec
    truth=items+[s,t,tot]
    got=read(render(rec,rng,level))
    return {"seed":seed,"level":level,"truth":truth,"got":got}
if __name__=="__main__":
    from multiprocessing import Pool
    a,b=int(sys.argv[1]),int(sys.argv[2])
    with Pool(2) as p, open(sys.argv[3],"w") as fo:
        for r in p.imap(one,[(s,l) for s in range(a,b) for l in LEVELS],chunksize=8):
            fo.write(json.dumps(r)+"\n")
