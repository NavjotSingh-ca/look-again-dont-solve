import json, random, sys
from multiprocessing import Pool
from PIL import Image, ImageFilter
from ocr import *
from analyze_common import passes
V={"3x-lanczos":lambda im:im.resize((im.width*3//2,im.height*3//2),Image.LANCZOS),
   "median":lambda im:im.filter(ImageFilter.MedianFilter(3)),
   "unsharp":lambda im:im.filter(ImageFilter.UnsharpMask(2,150,2)),
   "half":lambda im:im.resize((im.width*3//4,im.height*3//4),Image.BICUBIC)}
def one(r):
    rng=random.Random(r['seed']*10+r['level']); rec=receipt(rng)
    im=render(rec,rng,r['level']); n=len(rec[0])
    out={"seed":r['seed'],"level":r['level'],"reproduced":read(im)==r['got'],"reads":{}}
    for k,f in V.items():
        g=read(f(im)); out["reads"][k]=g
        if passes(g,len(r['truth'])): break
    return out
if __name__=="__main__":
    rows=[json.loads(l) for l in open(sys.argv[1])]
    todo=[r for r in rows if not passes(r['got'],len(r['truth']))]
    print(len(todo),flush=True)
    with Pool(2) as p, open(sys.argv[2],"w") as fo:
        for o in p.imap(one,todo,chunksize=8): fo.write(json.dumps(o)+"\n")
