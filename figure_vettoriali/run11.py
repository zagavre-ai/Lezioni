import sys; sys.path.insert(0,'/home/user/w/vec')
from vecfig import *
def run(n,ids,dark=(),extra=(),G=None,two=False,**kw):
    S=4; src=f'/home/user/w/figs/{n}.png'
    if G is None:
        G,up=groups2(n); json.dump(G,open(f'/home/user/w/vec/{n}_G.json','w'))
    L=[]
    for i,v in ids.items():
        t,r=(v,0) if isinstance(v,str) else v[:2]; g=G[i]
        L.append(dict(x=g['x'],y=g['y'],w=g['w'],h=g['h'],t=t,rot=r,col='blue'))
    for t,reg in dark:
        b=inkbox(n,reg); L.append(dict(**b,t=t,rot=0,col='dark'))
    L+=list(extra)
    if not two: kw.setdefault('dark_thr2',170); kw.setdefault('dark_thr3',170); kw.setdefault('mid_col','#3b3b3b'); kw.setdefault('dark_col','#3b3b3b')
    build(f'/home/user/w/vec/{n}.svg',src,L,**kw)
    return L

def start_above_line(n,g,S=4,pad=2):
    """text pixels of a blue group whose dotted horizontal line sits at its bottom: return rot_item"""
    x0,y0,w,h=[v/S for v in (g['x'],g['y'],g['w'],g['h'])]
    im=cv2.imread(f'/home/user/w/figs/{n}.png'); up=cv2.resize(im,None,fx=S,fy=S,interpolation=cv2.INTER_CUBIC)
    m=blue_mask(up)[g['y']:g['y']+g['h'],g['x']:g['x']+g['w']]
    rows=m.sum(1); ly=int(np.argmax(rows))/S+y0
    return rot_item(n,lambda x,y:(x>=x0)&(x<=x0+w)&(y>=y0)&(y<ly-0.6),S)
def cmp(n,box=None,scale=1):
    render(f'/home/user/w/vec/{n}.svg',f'/home/user/w/vec/{n}_r.png',scale)
    a=cv2.imread(f'/home/user/w/vec/{n}_r.png'); b=cv2.resize(cv2.imread(f'/home/user/w/figs/{n}.png'),(a.shape[1],a.shape[0]))
    if box: x0,y0,x1,y1=[int(v*scale) for v in box]; a=a[y0:y1,x0:x1]; b=b[y0:y1,x0:x1]
    cv2.imwrite(f'/home/user/w/vec/{n}_cmp.png',cv2.hconcat([b,a]))
