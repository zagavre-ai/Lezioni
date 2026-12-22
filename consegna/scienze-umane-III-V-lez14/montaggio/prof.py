from core import *
from PIL import Image
import slides, lib, lib2
SEG=json.load(open(Wd+'tr.json'))
WORDS=[]
for _s in SEG:
    for t,w in _s['parole']:
        if w.startswith(' ') or not WORDS: WORDS.append([t,w.strip()])
        else: WORDS[-1][1]+=w
WORDS=[(t,re.sub(r"[^\wàèéìòù]","",w.lower())) for t,w in WORDS if re.sub(r"[^\wàèéìòù]","",w.lower())]
def tw(ph,after,fallback=None):
    p=[re.sub(r"[^\wàèéìòù]","",x.lower()) for x in ph.split()]
    for i,(t,w) in enumerate(WORDS):
        if t>=after and w==p[0] and all(i+j<len(WORDS) and WORDS[i+j][1]==p[j] for j in range(len(p))): return t
    return fallback if fallback is not None else after
def subr(a,b,pre=1.2,post=0.3):
    """sottointervalli sorgente: pause oltre 2,5 s ridotte a ~1 s"""
    prev=max([s['fine'] for s in SEG if s['fine']<=a+0.05]+[0]); nxt=min([s['inizio'] for s in SEG if s['inizio']>=b-0.05]+[1711])
    s0=max(a-pre,prev+0.1,0); e1=min(b+post,nxt-0.1)
    segs=[s for s in SEG if s['inizio']>=a-0.05 and s['fine']<=b+0.05]
    out=[];cur=s0
    for x,y in zip(segs,segs[1:]):
        if y['inizio']-x['fine']>2.5:
            out.append((cur,x['fine']+0.5)); cur=y['inizio']-0.5
    out.append((cur,e1)); return out
# ---- stati delle slide, in tempo sorgente
CARDS=[ # (t, slide, card)
 (0,'S2',None),(tw('nascita del termine',120),'S2',0),(tw('definizione principale',135),'S2',1),(tw('radici storiche',148),'S2',2),
 (163.0,'S3a',None),(tw('sfida concettuale',165),'S3a',0),(tw('svolta tecnologica',186),'S3a',1),(tw('impatto',199,201.7),'S3b',0),
 (214.5,'S4',None),(tw('nicchia',330,338.7),'S4',0),(355.6,'S4',1),(365.9,'S4',2),
 (399.5,'S5a',None),(400.9,'S5a',0),(595.1,'S5a',1),(tw('evoluzione',598,609.0),'S5b',0),(621.7,'S5b',1),
 (629.9,'S6',None),(631.7,'S6',0),(642.1,'S6',1),(653.6,'S6',2),
 (677.0,'S7',None),(812.8,'S7',0),(829.2,'S7',1),(837.2,'S7',2),
 (848.0,'S8a',None),(971.7,'S8a',0),(986.3,'S8a',1),(tw('apocalittici',1008,1013.0),'S8b',0),(1088.8,'S8a',0),(1151.0,'S8a',1),(1195.2,'S8a',None),
 (1272.5,'S9',None),(1364.7,'S9',0),(1374.3,'S9',1),(1383.3,'S9',2),
 (1393.0,'S10',None),(1467.6,'S10',0),(1479.9,'S10',1),(1493.6,'S10',2),
 (1505.5,'S11',None),(1508.5,'S11',0),(1519.7,'S11',1),(1533.2,'S11',2)]
CARDS.sort()
PAGE={k:3+i for i,k in enumerate(slides.ORD)}
def stpng(sid,card):
    p=B+'png/sl_%s_%s.png'%(sid,card)
    if not os.path.exists(p):
        t,c,kw=slides.get(sid); im=lib.slide_img(t,c,card,PAGE[sid],kw)
        bg=Image.new('RGB',im.size,(255,255,255)); bg.paste(im,(0,0),im); bg.save(p)
    return p
def state_at(t):
    cur=CARDS[0]
    for c in CARDS:
        if c[0]<=t: cur=c
    return cur[1],cur[2]
def states_for(subs):
    out=[]
    for a,b in subs:
        pts=sorted({a,b}|{c[0] for c in CARDS if a<c[0]<b})
        for x,y in zip(pts,pts[1:]):
            s=state_at(x+1e-6); p=stpng(*s)
            if out and out[-1][0]==p: out[-1]=(p,out[-1][1]+(y-x))
            else: out.append((p,y-x))
    return out
SRC=Wd+'lezione14.mp4'
SRCGAIN=None
def srcgain():
    global SRCGAIN
    if SRCGAIN is None: SRCGAIN=7.5
    return SRCGAIN
def prof_clip(name,a,b,states=None,cover_png=None,cover_title=None):
    o=OUT+name+'.mp4'
    if os.path.exists(o): return o
    subs=subr(a,b); D=sum(y-x for x,y in subs)
    if cover_png: sts=[(cover_png,D)]
    else: sts=states_for(subs)
    lst=B+'png/%s.txt'%name; concat_list(sts,lst)
    n=len(subs); cmd=['ffmpeg','-v','error','-y']
    for x,y in subs: cmd+=['-ss','%.3f'%x,'-t','%.3f'%(y-x),'-i',SRC]
    cmd+=['-f','concat','-safe','0','-i',lst,'-i',KIT+'suoni/trans.wav','-loop','1','-i',B+'mask.png']
    iP,iT,iM=n,n+1,n+2
    fg=''; vl=''
    for i,(x,y) in enumerate(subs):
        fg+='[%d:v]setpts=PTS-STARTPTS[v%d];[%d:a]asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st=%.3f:d=0.02[a%d];'%(i,i,i,max(0,y-x-0.02),i)
        vl+='[v%d][a%d]'%(i,i)
    fg+='%sconcat=n=%d:v=1:a=1[vc][ac];'%(vl,len(subs))
    fg+='[vc]crop=184:138:853:340,scale=412:309:flags=lanczos,unsharp=5:5:0.8,eq=contrast=1.04:saturation=1.05,format=yuva420p[cam0];[%d:v]format=gray[mk]'%iM+';[cam0][mk]alphamerge[cam];'
    if cover_png:
        cmd+=['-stream_loop','-1','-i',B+'bg_blue.mp4']
        fg+='[%d:v]trim=0:%.3f,setpts=PTS-STARTPTS[bg];[bg][cam]overlay=1428:148[b1];[b1][%d:v]overlay=eof_action=repeat,'%(iM+1,D,iP)
    else:
        fg+='[%d:v]fps=30,format=yuv420p[st];[st][cam]overlay=1428:148,'%iP
    fg+='fps=30,fade=t=in:d=0.3,fade=t=out:st=%.3f:d=0.3,tpad=stop_mode=clone:stop_duration=0.6,format=yuv420p[v];'%(D-0.3)
    fg+='[ac]highpass=f=70,afftdn=nr=6:nf=-45,volume=%.2fdB,alimiter=limit=0.89:level=disabled,aformat=sample_rates=48000:channel_layouts=stereo[pa];'%srcgain()
    fg+='[%d:a]aformat=sample_rates=48000:channel_layouts=stereo,atrim=0:1.3,afade=t=out:st=0.7:d=0.6,volume=-9dB[tr];'%iT+'[pa][tr]amix=inputs=2:normalize=0:duration=first,afade=t=out:st=%.3f:d=0.05,apad=pad_dur=0.2[aout]'%(D-0.05)
    sh(cmd+['-filter_complex',fg,'-map','[v]','-map','[aout]',]+tailopt(D)+ENC+[o])
    return o
