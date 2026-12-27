import math
M='/tmp/claude-0/s/751120197615/scratchpad/z/p/ppt/media/image%d.png'
OUT='/home/user/Lezioni/figure/fig%d.svg'
WH=(255,255,255); GREY=(111,111,110); BLUE=(0,160,229)
def b2(x0,y0,x1,y1): return (int(x0//2),int(y0//2),int(math.ceil(x1/2)),int(math.ceil(y1/2)))
def T(box,s,ink,color=None,w=400,bg=WH,two=True,**k):
    d=dict(box=b2(*box) if two else box,s=s,ink=ink,color=color or ink,bg=bg,weight=w,tol=70,tmin=0.12,grow=2); d.update(k); return d
