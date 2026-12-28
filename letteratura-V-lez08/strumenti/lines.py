import numpy as np
from PIL import Image
M='/tmp/claude-0/s/546421751065/scratchpad/work/letteratura-V-lez08/pptx/x/ppt/media/'
# image: (x0,x1,y0,y1)
RECT={
 'image11':(250,1215,0,873),
 'image12':(0,990,0,447),
 'image14':(0,1060,0,646),
 'image15':(0,1060,0,850),
 'image16':(0,1060,0,403),
 'image19':(225,920,0,1342),
 'image20':(225,780,0,235),
 'image21':(0,640,0,925),
 'image22':(0,640,0,886),
 'image23':(225,780,0,300),
 'image24':(365,1040,0,771),
 'image25':(0,574,0,778),
 'image26':(0,700,0,597),
 'image27':(225,900,0,235),
 'image28':(0,700,0,665),
 'image29':(0,650,0,610),
}
def bands(name,gap=14):
    x0,x1,y0,y1=RECT[name]
    im=np.asarray(Image.open(M+name+'.jpg').convert('L'))[y0:y1,x0:x1]
    ink=(im<150).sum(1)>2
    out=[];s=None;last=None
    for y,v in enumerate(ink):
        if v:
            if s is None:s=y
            last=y
        elif s is not None and y-last>gap:
            out.append((s+y0,last+y0));s=None
    if s is not None:out.append((s+y0,last+y0))
    return out
if __name__=='__main__':
    for n in RECT:
        b=bands(n);print(n,len(b),[ (a,c-a) for a,c in b])
