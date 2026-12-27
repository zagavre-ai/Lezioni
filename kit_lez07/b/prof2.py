import json,math,re,os,sys,statistics
sys.path.insert(0,'/home/user/w/b'); sys.path.insert(0,'/home/user/w/vec')
import prof,eng,pptx_imgs
from prof import est_h,W
VW,VH=1374,614; DWELL=4.5
EXTRA=[]
SVG='/home/user/w/vec/svg/'
def fig_info(path):
    b=os.path.basename(path).split('.')[0]; sv=SVG+b+'.svg'
    if not os.path.exists(sv): return None
    s=open(sv).read(2000); m=re.search(r'viewBox="0 0 (\d+) (\d+)"',s); w,h=int(m.group(1)),int(m.group(2))
    try:
        from applyfix import final_words
        mh=statistics.median([x['h'] for x in final_words(b) if len(x['t'])>=3]) 
    except Exception: mh=12
    return dict(src=sv,w=w,h=h,mh=max(mh,6))
def group2(cs,page_of=lambda t:0):
    slides=[];cur=None
    for c in cs:
        a=c['a']; pg=page_of(a); imgs=[i for i in pptx_imgs.images_for(pg) if fig_info(i)]
        def fits(cards,imgs):
            H=236 if imgs else 790; mx=1 if imgs else 3
            if len(cards)>mx: return None
            for fs in (40,36,32,30,28 if imgs else 30):
                if sum(est_h(x['text'],fs) for x in cards)+22*(len(cards)-1)<=H: return fs
            return None
        if cur and cur['imgs']==imgs and c['t0']-cur['t0']<70:
            fs=fits(cur['cards']+[c],imgs)
            if fs: cur['cards'].append(c); cur['fs']=fs; continue
        fs=fits([c],imgs)
        if not fs and imgs: imgs=[]; fs=fits([c],imgs)
        cur={'t0':c['t0'],'imgs':imgs,'cards':[c],'fs':fs or 30}; slides.append(cur)
    return slides
def windows_for(f,z):
    ww,wh=VW/z,VH/z; nx=max(1,math.ceil(f['w']/ww-0.02)); ny=max(1,math.ceil(f['h']/wh-0.02)); out=[]
    for j in range(ny):
        xs=list(range(nx)); 
        if j%2: xs=xs[::-1]
        for i in xs:
            cx=(f['w']/2 if nx==1 else ww/2+(f['w']-ww)*i/(nx-1)); cy=(f['h']/2 if ny==1 else wh/2+(f['h']-wh)*j/(ny-1))
            out.append((cx,cy))
    return out
def html_for2(slides,title,kw,dur,page0,out,intro=False):
    # corse: slide consecutive con le stesse figure
    runs=[];
    for s in slides:
        if s['imgs']:
            if runs and runs[-1]['imgs']==s['imgs'] and abs(runs[-1]['t1']-s['t0'])<1e-3: runs[-1]['t1']=s['t1']
            else: runs.append(dict(imgs=s['imgs'],t0=s['t0'],t1=s['t1']))
    figs=[];idx={}
    wins=[]
    for ri,r in enumerate(runs):
        infos=[]
        for p in r['imgs']:
            if p not in idx: idx[p]=len(figs); figs.append(fig_info(p))
            infos.append((idx[p],figs[idx[p]]))
        T=r['t1']-r['t0']; share=T/len(infos)
        for k,(ix,f) in enumerate(infos):
            zf=min(VW/f['w'],VH/f['h']); zp=max(zf,min(3.2,26.0/f['mh']))
            z=zp
            while z>zf*1.02 and len(windows_for(f,z))*DWELL>share: z*=0.93
            if z<=zf*1.02: z=zf; ws=[(f['w']/2,f['h']/2)]
            else: ws=windows_for(f,z)
            t0=r['t0']+k*share
            for q,(cx,cy) in enumerate(ws): wins.append(dict(t=t0+share*q/len(ws),img=ix,cx=cx,cy=cy,z=z,run=ri))
    r_=[dict(t0=r['t0'],t1=r['t1']) for r in runs]
    EXTRA[:]=[w['t'] for w in wins]
    D=dict(slides=slides,title=title,kw=kw,dur=dur,page0=page0,intro=intro,figs=figs,wins=wins,runs=r_)
    h=open(W+'b/slide2.html').read().replace('/*DATA*/','const D='+json.dumps(D,ensure_ascii=False)+';')
    open(out,'w').write(h)
prof.group=group2; prof.html_for=html_for2
_orig=eng.render_track
def rt(html,ev,dur,out,wd,**kw): return _orig(html,list(ev)+list(EXTRA),dur,out,wd,**kw)
prof.render_track=rt
build=prof.build
