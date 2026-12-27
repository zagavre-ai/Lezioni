import sys; sys.path.insert(0,'/home/user/w/vec')
from vecfig import *
def peaks(v,thr,gap=6):
    idx=np.nonzero(v>thr)[0]; out=[]; 
    for i in idx:
        if out and i-out[-1][-1]<=gap: out[-1].append(i)
        else: out.append([i])
    return [(g[0],g[-1]) for g in out]
def grid(n,x0=0,y0=0,x1=None,y1=None,frac=0.6,thr=30):
    im=cv2.imread(f'/home/user/w/figs/{n}.png'); H,W=im.shape[:2]; x1=x1 or W; y1=y1 or H
    g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY).astype(int)
    nonw=(g<225).astype(int)[y0:y1,x0:x1]
    cols=nonw.sum(0); rows=nonw.sum(1)
    return [(a+x0,b+x0) for a,b in peaks(cols,frac*(y1-y0))],[(a+y0,b+y0) for a,b in peaks(rows,frac*(x1-x0))]
if __name__=='__main__':
    n=sys.argv[1]; vx,hy=grid(n,*map(int,sys.argv[2:6])) if len(sys.argv)>2 else grid(n)
    print('V',vx); print('H',hy)

def inkext(im,x0,y0,x1,y1,light=False,thr=200):
    r=im[y0:y1,x0:x1]; g=cv2.cvtColor(r,cv2.COLOR_BGR2GRAY)
    m=(g>thr) if light else (g<thr)
    ys,xs=np.nonzero(m)
    if len(xs)==0: return None
    return xs.min()+x0,ys.min()+y0,xs.max()-xs.min()+1,ys.max()-ys.min()+1
def tspan(spans,L,fs,x,y,anchor='start',weight=400,fam='Figtree'):
    inner=''.join(f'<tspan fill="{c}">{html.escape(t)}</tspan>' for t,c in spans)
    return f'<text x="{x:.2f}" y="{y:.2f}" font-family="{fam}" font-weight="{weight}" font-size="{fs:.2f}" textLength="{L:.2f}" lengthAdjust="spacingAndGlyphs">{inner}</text>'
def fit_text(spans,box,weight=400,capref='0'):
    """box = ink bbox (x,y,w,h) of the cell text in source; returns svg text placed so ink fits box"""
    t=''.join(s for s,_ in spans)
    f=ImageFont.truetype(FB if weight>=600 else FR,100); bb=f.getbbox(t); asc=f.getmetrics()[0]
    th=bb[3]-bb[1]; tw=bb[2]-bb[0]
    x,y,w,h=box; k=h/th*1.0
    # height includes descenders/ascenders of whole string; scale by height fit but cap by width
    k=min(k,w/tw*1.25)
    fs=100*k; X=x-bb[0]*k/1.0; Y=y+(asc-bb[1])*k
    return tspan(spans,w,fs,X*1.0,Y,weight=weight)

def cell_lines(im,x0,y0,x1,y1,light=False,thr=200,gap=5):
    r=im[y0:y1,x0:x1]; g=cv2.cvtColor(r,cv2.COLOR_BGR2GRAY)
    m=(g>thr) if light else (g<thr)
    rows=m.sum(1)>0; out=[]; cur=None
    for i,v in enumerate(rows):
        if v:
            if cur and i-cur[1]<=gap: cur[1]=i
            elif cur and i-cur[1]>gap: out.append(cur); cur=[i,i]
            else: cur=[i,i]
    if cur: out.append(cur)
    res=[]
    for a,b in out:
        ys,xs=np.nonzero(m[a:b+1]); res.append((int(xs.min()+x0),int(a+y0),int(xs.max()-xs.min()+1),int(b-a+1)))
    return res
def b64img(im,x0,y0,x1,y1,fmt='.jpg',q=92):
    import base64
    ok,buf=cv2.imencode(fmt,im[y0:y1,x0:x1],[cv2.IMWRITE_JPEG_QUALITY,q]); return base64.b64encode(buf).decode()
def table_svg(n,vx,hy,hdr_fill,line_col,head_cells,body,sw_col=None,body_col='#1a1a1a',head_col='#fff',hdr_h=1,wt=500,bold_cols=(),edge_col=None,lw=3,fills=None,tcol=None):
    im=cv2.imread(f'/home/user/w/figs/{n}.png'); H,W=im.shape[:2]
    s=[f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {W} {H}" width="{W}" height="{H}"><rect width="{W}" height="{H}" fill="#fff"/>']
    s.append(f'<rect x="{vx[0]}" y="{hy[0]}" width="{vx[-1]-vx[0]}" height="{hy[hdr_h]-hy[0]}" fill="{hdr_fill}"/>')
    if sw_col is not None:
        for r in range(len(hy)-1-hdr_h):
            y0=int(hy[r+hdr_h]+lw+4); y1=int(hy[r+hdr_h+1]-lw-4); x0=int(vx[sw_col]+lw+4); x1=int(vx[sw_col+1]-lw-1)
            # swatch = bounding box of non-white content
            g=cv2.cvtColor(im[y0:y1,x0:x1],cv2.COLOR_BGR2GRAY); ys,xs=np.nonzero(g<246)
            if len(xs): 
                a,b,c,d=xs.min()+x0,ys.min()+y0,xs.max()+x0+1,ys.max()+y0+1
                s.append(f'<image x="{a}" y="{b}" width="{c-a}" height="{d-b}" preserveAspectRatio="none" xlink:href="data:image/jpeg;base64,{b64img(im,a,b,c,d)}"/>')
    for y in hy: s.append(f'<line x1="{vx[0]}" x2="{vx[-1]}" y1="{y}" y2="{y}" stroke="{line_col}" stroke-width="{lw}"/>')
    for x in vx: s.append(f'<line x1="{x}" x2="{x}" y1="{hy[0]}" y2="{hy[-1]}" stroke="{line_col}" stroke-width="{lw}"/>')
    for c,lines in head_cells.items():
        bl=cell_lines(im,int(vx[c])+6,int(hy[0])+6,int(vx[c+1])-6,int(hy[hdr_h])-6,light=True,thr=225)
        for (t,b) in zip(lines,bl): s.append(fit_text([(t,head_col)],b,weight=600))
    for (r,c),lines in body.items():
        y0,y1=int(hy[r+hdr_h])+lw+3,int(hy[r+hdr_h+1])-lw-3; x0,x1=int(vx[c])+lw+3,int(vx[c+1])-lw-3
        bl=cell_lines(im,x0,y0,x1,y1,thr=170)
        if len(bl)!=len(lines): print('MISMATCH',n,r,c,len(bl),len(lines),lines)
        for (t,b) in zip(lines,bl):
            sp=t if isinstance(t,list) else [(t,body_col)]
            s.append(fit_text(sp,b,weight=(700 if c in bold_cols else wt)))
    s.append('</svg>'); return ''.join(s)

def split_lines(im,x0,y0,x1,y1,N,thr=150,minsep=14):
    r=im[y0:y1,x0:x1]; g=cv2.cvtColor(r,cv2.COLOR_BGR2GRAY); m=(g<thr)
    prof=m.sum(1).astype(float); k=np.ones(3)/3; sp=np.convolve(prof,k,'same')
    ys=np.nonzero(prof>0)[0]; a,b=ys.min(),ys.max()
    cand=[i for i in range(a+4,b-3) if sp[i]<=sp[i-1] and sp[i]<=sp[i+1]]
    cand.sort(key=lambda i:sp[i]); cuts=[]
    for i in cand:
        if all(abs(i-c)>=minsep for c in cuts): cuts.append(i)
        if len(cuts)==N-1: break
    cuts.sort(); edges=[a]+cuts+[b+1]; out=[]
    for s_,e_ in zip(edges[:-1],edges[1:]):
        sub=m[s_:e_]; yy,xx=np.nonzero(sub)
        out.append((int(xx.min()+x0),int(yy.min()+s_+y0),int(xx.max()-xx.min()+1),int(yy.max()-yy.min()+1)))
    return out
