# pezzi del docente: clip cam+audio con le pause lunghe accorciate, slide a card sincronizzate
import sys; sys.path.insert(0,'/tmp/claude-0/w/build')
import math
import scn
from scn import *
import content as C
from cards import SLIDES,ACTS,BLK
SLIDE_BLK={}
for b,l in BLK.items():
    for i in l: SLIDE_BLK[i]=b
def make_clip(blk):
    cam=f'{OUT}/{blk}_cam.mkv'; wav=f'{OUT}/{blk}_aud.wav'
    if os.path.exists(cam) and os.path.exists(wav) and os.path.exists(f'{OUT}/{blk}_clip.ok'): return cam,wav
    sg=C.segs(blk); vs=[];as_=[]
    for i,(s,e) in enumerate(sg):
        v=f'{OUT}/{blk}_v{i}.mkv'; a=f'{OUT}/{blk}_a{i}.wav'
        ff(['-ss',f'{s:.3f}','-t',f'{e-s:.3f}','-i',SRC,'-vf',CAM_FILTER.replace(',format=rgba','')+',setpts=PTS-STARTPTS','-r','30','-c:v','libx264','-preset','veryfast','-crf','12','-pix_fmt','yuv444p','-an',v])
        ff(['-ss',f'{s:.3f}','-t',f'{e-s:.3f}','-i',PROF_WAV,'-af',f'afade=t=in:d=0.02,afade=t=out:st={max(0,e-s-0.02):.3f}:d=0.02','-ar','48000','-c:a','pcm_s16le',a])
        vs.append(v);as_.append(a)
    for lst,out,kind in ((vs,cam,'v'),(as_,wav,'a')):
        l=f'{OUT}/{blk}_{kind}.txt'; open(l,'w').write(''.join(f"file '{x}'\n" for x in lst))
        ff(['-f','concat','-safe','0','-i',l,'-c','copy',out])
    for x in vs+as_: os.remove(x)
    open(f'{OUT}/{blk}_clip.ok','w').write('1')
    return cam,wav
HC={}
def est_h(c):
    k=c[0]+c[1]
    if k not in HC:
        body=cards_html(['<b>%s</b> %s'%(esc(c[0]),esc(c[1]))],None,322)
        h=frame_white('x','t',1,body,cam=True)
        r=shot(h,'/tmp/claude-0/w/_m.png',check="[...document.querySelectorAll('#stack > .card')].map(e=>e.getBoundingClientRect().height)[0]")
        HC[k]=r+20
    return HC[k]
def pack(cards, cap=968-322+20, maxn=3):
    scr=[];cur=[];h=0
    for i,c in enumerate(cards):
        eh=est_h(c)
        if cur and (h+eh>cap or len(cur)>=maxn): scr.append(cur);cur=[];h=0
        cur.append(i);h+=eh
    if cur: scr.append(cur)
    if len(scr)>1 and len(scr[-1])==1:
        prev=scr[-1][0]-1
        if h+est_h(cards[prev])<=cap: scr[-1]=[prev]+scr[-1]
    return scr
def screen_png(si,scr_i,scr,active,page,path):
    s=SLIDES[si]; cards=[ '<b>%s</b> %s'%(esc(l),esc(t)) for l,t in s['cards']]
    cs=[cards[i] for i in scr]; act=None if active is None else scr.index(active)
    body=cards_html(cs,act,top=322)
    sec=SEC(s['arg'])
    h=frame_white(sec,s['title'],page,body,cam=True,kw=s['kw'][:5],title_lines=1)
    r=shot(h,path,check=CHK)
    if r[1]>968: print('!!! OVERFLOW',si,scr,r)
    return path
def scene_prof(name, blk, lead=None):
    d=C.D[blk]; lead=d.get('lead',C.LEAD) if lead is None else lead
    if not need(name): return finish(name,dur(f'{OUT}/{name}.mkv'),f'{OUT}/{name}.mkv','D'+blk[1:])
    cam,wav=make_clip(blk); total=dur(wav)
    sts=[]; shots={}
    for si in BLK[blk]:
        s=SLIDES[si]; scr=pack(s['cards']); 
        pages={k:newpage() for k in range(len(scr))}
        t0=C.tp(blk,max(s['t0'],d['a'])); first=True
        # evento iniziale: nessuna card accesa, schermata 1
        evs=[(t0,None)]+[(C.tp(blk,t-0.2),ci) for t,ci in ACTS[si]]
        cur=0
        for t,ci in evs:
            if ci is not None and ci not in scr[cur]:
                cand=[k for k,sc in enumerate(scr) if ci in sc]; cur=cand[0]
            key=(si,cur,ci)
            if key not in shots:
                p=f'{OUT}/{name}_{si}_{cur}_{"n" if ci is None else ci}.png'; screen_png(si,cur,scr[cur],ci,pages[cur],p); shots[key]=p
            sts.append((shots[key],t))
        for k in range(len(scr)):
            lastp=[p for (kk,pp) in [(k2,p2) for (s2,k2,c2),p2 in shots.items() if s2==si and k2==k] for p in [pp]]
            PAGES.append((lastp[-1],pages[k]))
    sts[0]=(sts[0][0],0)
    clean=[];lt=-1
    for p,t in sts:
        if t<=lt: t=lt+0.05
        clean.append((p,t)); lt=t
    bg=states_video(clean,total,f'{OUT}/{name}_bg.mp4',fade=0.25)
    ev=[(wav,0,1.0,0,0),(trans_short(),0,0.5,0,0)]
    mk=compose(name,total,bg,cam=('clip',cam),prevpng=prev['png'],events=ev)
    return finish(name,total,mk,'D'+blk[1:])
def scene_intro_prof(name):
    d=C.D['D0']
    if not need(name): return finish(name,dur(f'{OUT}/{name}.mkv'),f'{OUT}/{name}.mkv','D0')
    cam,wav=make_clip('D0'); total=dur(wav)
    p=f'{OUT}/{name}.png'; cover_png(p,True)
    bg=states_video([(p,0)],total,f'{OUT}/{name}_bg.mp4')
    mk=compose(name,total,bg,cam=('clip',cam),prevpng=prev['png'],events=[(wav,0,1.0,0,0),(trans_short(),0,0.5,0,0)])
    return finish(name,total,mk,'D0')
