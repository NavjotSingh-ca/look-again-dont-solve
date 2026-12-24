# run from the repository root: python3 code/make_figures.py
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image, ImageDraw, ImageFont
BLUE,GREY,INK,MUTED="#2a78d6","#b9b8b2","#0b0b0b","#52514e"
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":11,"axes.edgecolor":"#c9c8c2","text.color":INK,
                     "xtick.color":MUTED,"ytick.color":INK})
# 1. what happens after a failed check
fig,ax=plt.subplots(figsize=(9,3.4),dpi=200)
rows=[("Read the image again",0,"0% wrong   (0 of 1,790)",GREY),
      ("Fix one likely typo",15/678*100,"2.2% wrong   (15 of 678)",GREY),
      ("Force it to balance",877/1556*100,"56% wrong   (877 of 1,556)",BLUE)]
for i,(n,v,l,c) in enumerate(rows):
    ax.barh(i,v,height=.5,color=c); ax.text(v+1,i,l,va="center")
ax.set_yticks(range(3),[r[0] for r in rows]); ax.invert_yaxis(); ax.set_xlim(0,100); ax.set_xticks([])
ax.tick_params(length=0); [ax.spines[s].set_visible(False) for s in ("top","right","bottom")]
fig.suptitle("Receipts accepted after a failed check: how many were wrong?",x=.02,ha="left",fontsize=13,fontweight="bold")
fig.tight_layout(); fig.savefig("figures/after-a-failed-check.png",facecolor="white"); plt.close()
# 2. blind spot of the tax line
fig,ax=plt.subplots(figsize=(9,3.8),dpi=200)
for r,c,ls,lw in ((5,BLUE,"-",2.5),(13,"#8a8983","-",1.8),(15,"#8a8983","--",1.8)):
    ax.plot([0,100/r],[100,0],color=c,ls=ls,lw=lw,label=f"{r}% tax")
ax.set_xlim(0,21); ax.set_ylim(0,104); ax.set_xlabel("Cents added to both subtotal and total",color=MUTED)
ax.set_yticks([0,25,50,75,100],["0%","25%","50%","75%","100%"]); ax.tick_params(length=0)
ax.grid(axis="y",color="#ecebe6"); [ax.spines[s].set_visible(False) for s in ("top","right","left")]
ax.legend(frameon=False)
ax.set_title("Share of changes the tax line fails to notice",loc="left",fontweight="bold")
fig.tight_layout(); fig.savefig("figures/tax-blind-spot.png",facecolor="white"); plt.close()
# 3. the receipt that fooled every check
im=Image.open("paper/fooled.png").convert("RGB"); W,H=im.size
out=Image.new("RGB",(W+430,H),"white"); out.paste(im,(0,0)); d=ImageDraw.Draw(out)
B="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"; f=ImageFont.truetype(B,30)
for i,t in ((2,"read as 2.23   (-9.00)"),(3,"read as 9.53   (+9.00)")):
    y=(20+40*i)*2
    d.rounded_rectangle([20,y-8,W-18,y+66],radius=10,outline=BLUE,width=4); d.text((W+15,y+12),t,font=f,fill=BLUE)
d.text((W+15,(20+40*7)*2+8),"Sum still 37.98.",font=f,fill=INK)
d.text((W+15,(20+40*8)*2+8),"Every check passes.",font=f,fill=INK)
out.save("figures/fooled-receipt.png")
