import sys,json,cv2,numpy as np
sys.path.insert(0,'/home/user/w/vec')
from vec2 import *
from runvec import CFG
def dump(n):
    bgr=load(n); cfg=CFG[n]; photos=[snap(bgr,p) for p in cfg.get('photos',())]
    ws=ocr_words(bgr,psm=11,minconf=10)
    def inph(w):
        cx,cy=w['x']+w['w']/2,w['y']+w['h']/2
        return any(x<=cx<=x+ww and y<=cy<=y+hh for x,y,ww,hh in photos)
    ws=[w for w in ws if not inph(w) and w['t'].strip()]
    ws=tighten(bgr,ws)
    for i,w in enumerate(ws): w['id']=i; [w.__setitem__(k,round(float(w[k]),1)) for k in 'xywhc']
    b=n.split('.')[0]; json.dump(ws,open(f'words/{b}.json','w'),ensure_ascii=False)
    H,W=bgr.shape[:2]; s=3 if W<1000 else 1.5
    big=cv2.resize(bgr,None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC)
    for w in ws:
        x,y,ww,hh=[int(v*s) for v in(w['x'],w['y'],w['w'],w['h'])]
        cv2.rectangle(big,(x,y),(x+ww,y+hh),(0,0,255),1); cv2.putText(big,str(w['id']),(x,max(y-2,10)),0,0.45,(255,0,0),1)
    th=int(1000); k=0
    for y0 in range(0,big.shape[0],th-100):
        for x0 in range(0,big.shape[1],1700-100):
            t=big[y0:y0+th,x0:x0+1700]
            if t.size: cv2.imwrite(f'tiles/{b}_{k}.png',t); k+=1
    return len(ws),k
if __name__=='__main__':
    for n in (sys.argv[1:] or list(CFG)): print(n,*dump(n),flush=True)
