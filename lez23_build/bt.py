import json, os, subprocess, sys, math
from lib import *
import content as C, slides
os.makedirs('clips',exist_ok=True); os.makedirs('aud',exist_ok=True); os.makedirs('sc',exist_ok=True)
SRC='/home/user/work/mat/LEZIONE23.mp4'
# mappa schermate
CH=slides.chunks(C.SL) if not os.path.exists('chunks.json') else {int(k):v for k,v in json.load(open('chunks.json')).items()}
json.dump(CH,open('chunks.json','w'))
def locate(sl,card):
    for ci,ch in enumerate(CH[sl]):
        if card in ch: return ci,ch.index(card)
ARGN={1:'01',2:'02',3:'03',4:'04'}
def screen_name(sl,card):
    ci,pos=locate(sl,card); return f's{sl}_{ci}_{pos}'
def all_screens(pages):
    """specs di tutte le schermate delle slide (una per card attiva)"""
    sp={}
    for p in C.PEZZI.values():
        for t,sl,card in p['ev']:
            ci,pos=locate(sl,card); ch=CH[sl][ci]; n=f's{sl}_{ci}_{pos}'
            k=int(p['arg'])
            sp[n]=dict(kick=f"{k:02d} · {C.ARG_BREVE[k-1]}",title=C.SL[sl][0],cards=[C.SL[sl][1][j] for j in ch],active=pos,cam=True,
                       prof=C.PROF,ruolo=C.RUOLO,foot=C.MATERIA,page=pages[(sl,ci)])
    return sp
def page_order():
    seen={}; n=2   # 1 = copertina, 2 = argomenti
    pg={}
    for key in ['P0','A1','A2','A3','A4']:
        for t,sl,card in C.PEZZI[key]['ev']:
            ci,_=locate(sl,card)
            if (sl,ci) not in pg: n+=1; pg[(sl,ci)]=n
    return pg,n
PG,NP=page_order()
CAMBOX=dict(x=873,y=332)
TRANS_X=[(60.4,693,416),(60.5,694,389),(60.6,750,323),(60.7,774,310),(60.8,829,312),(60.9,853,323),(61.2,857,326),(61.5,863,328),(61.7,867,332),(61.9,873,332)]
def lerp_expr(pts,i):
    # pts: (t,x,y) ; restituisce espressioni x,y lineari a tratti su T (tempo originale)
    ex=[];ey=[]
    first=pts[0]
    xs=f"{pts[0][1]}";ys=f"{pts[0][2]}"
    for (t0,x0,y0),(t1,x1,y1) in zip(pts,pts[1:]):
        xs=f"if(gte(T,{t1}),{x1},if(gte(T,{t0}),{x0}+({x1}-{x0})*(T-{t0})/({t1}-{t0}),{xs}))"
        ys=f"if(gte(T,{t1}),{y1},if(gte(T,{t0}),{y0}+({y1}-{y0})*(T-{t0})/({t1}-{t0}),{ys}))"
    return xs,ys
def piece_clip(key):
    p=C.PEZZI[key]; a,b=p['a'],p['b']
    cuts=[a]+[x for d in p.get('drop',[]) for x in d]+[b]
    segs=[(cuts[i],cuts[i+1]) for i in range(0,len(cuts),2)]
    off=max(0,a-1.0)
    # tempi di uscita
    acc=0;seg_out=[]
    for s,e in segs: seg_out.append((s,e,acc)); acc+=e-s
    D=math.ceil(acc*FPS)/FPS
    def tm(t):
        for s,e,o in seg_out:
            if t<=e+1e-6: return o+max(0,t-s)
        return acc
    # stati slide
    if key=='P0': st=[(0,'cover_cam')]
    else:
        st=[]
        for t,sl,card in p['ev']:
            n=screen_name(sl,card); ot=fr(tm(t))
            if not st or st[-1][1]!=n:
                if st and ot<=st[-1][0]: st[-1]=(st[-1][0],n)
                else: st.append((ot,n))
        st[0]=(0,st[0][1])
    chunks=[]
    for ci,(s0,e0,o0) in enumerate(seg_out):
        o1=o0+(e0-s0); last=(ci==len(seg_out)-1)
        d0=0 if ci==0 else fr(o0); d1=D if last else fr(o1)
        # stati nel chunk
        sub=[]
        for k,(t,n) in enumerate(st):
            tn=st[k+1][0] if k+1<len(st) else D
            a_=max(t,d0); b_=min(tn,d1)
            if b_>a_+1e-6: sub.append((a_-d0,b_-a_,n))
        parts=[]
        for k,(t,dd,n) in enumerate(sub):
            nf=round(dd*30); pf=f'clips/{key}_{ci}_{k}.mp4'
            subprocess.run(['ffmpeg','-v','error','-y','-loop','1','-framerate','30','-i',f'sc/{n}.png','-frames:v',str(nf),'-c:v','libx264','-preset','ultrafast','-crf','10','-pix_fmt','yuv420p','-r','30',pf],check=True)
            parts.append(pf)
        open(f'clips/{key}_list{ci}.txt','w').write('\n'.join(f"file '/home/user/work/b/{p_}'" for p_ in parts))
        Dc=d1-d0
        offc=max(0,s0-1.0)
        xs,ys=('873','332') if key!='P0' else lerp_expr([(t,x,y) for t,x,y in [(0,693,416)]+TRANS_X+[(99,873,332)]],0)
        xs=xs.replace('T',f'(t+{offc})');ys=ys.replace('T',f'(t+{offc})')
        fades=(f"fade=t=in:st=0:d=0.3," if ci==0 else "")+(f"fade=t=out:st={Dc-0.3:.4f}:d=0.3," if last else "")
        f=[f"[0:v]crop=184:138:x='{xs}':y='{ys}':exact=1,trim=start={s0-offc:.4f}:end={e0-offc:.4f},setpts=PTS-STARTPTS[cc]",
           "[cc]scale=412:309:flags=lanczos,unsharp=5:5:0.7:3:3:0.0,eq=contrast=1.05:saturation=1.06:brightness=0.01,format=rgba[cm]",
           "[cm][2:v]alphamerge[cm2]","[1:v]format=yuv420p[bg]",
           f"[bg][cm2]overlay=1428:148:format=auto:shortest=1,{fades}format=yuv420p[o]"]
        out=f'clips/{key}_c{ci}.mp4'
        subprocess.run(['ffmpeg','-v','error','-y','-ss',f'{offc:.3f}','-i',SRC,'-f','concat','-safe','0','-i',f'clips/{key}_list{ci}.txt','-i','mask.png',
         '-filter_complex',';'.join(f),'-map','[o]','-frames:v',str(round(Dc*30)),'-r','30','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p',out],check=True)
        chunks.append(out)
    open(f'clips/{key}_cat.txt','w').write('\n'.join(f"file '/home/user/work/b/{c}'" for c in chunks))
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'clips/{key}_cat.txt','-c','copy',f'clips/{key}.mp4'],check=True)
    # audio del pezzo (dal parlato pulito)
    afs=[]
    for i,(s,e,o) in enumerate(seg_out): afs.append(f"[0:a]atrim=start={s:.4f}:end={e:.4f},asetpts=PTS-STARTPTS[a{i}]")
    afs.append(''.join(f'[a{i}]' for i in range(len(seg_out)))+f"concat=n={len(seg_out)}:v=0:a=1,afade=t=in:st=0:d=0.04,afade=t=out:st={acc-0.04:.4f}:d=0.04[ao]")
    subprocess.run(['ffmpeg','-v','error','-y','-i','tprof.wav','-filter_complex',';'.join(afs),'-map','[ao]','-ar','48000',f'aud/{key}.wav'],check=True)
    json.dump(dict(D=D,acc=acc,segs=seg_out,states=st),open(f'clips/{key}.json','w'))
    return D
if __name__=='__main__':
    from PIL import Image, ImageDraw
    m=Image.new('L',(412*4,309*4),0);ImageDraw.Draw(m).rounded_rectangle((0,0,412*4-1,309*4-1),56,fill=255);m=m.resize((412,309),Image.LANCZOS)
    r=Image.new('RGBA',(412,309),(255,255,255,255));r.putalpha(m);r.save('mask.png')
    if sys.argv[1]=='screens':
        sp=all_screens(PG)
        arg_cards=[(f'{ARGN[i+1]}',C.ARGOMENTI[i]) for i in range(4)]
        # copertina
        base=dict(kick="Scienze umane · Videolezione",foot=C.MATERIA,prof=C.PROF,ruolo=C.RUOLO)
        sp['cover_cam']=dict(base,title=C.TITOLO,tfs=84,cards=[("Argomenti",""+" · ".join(C.ARG_BREVE))] ,active=None,cam=True,page=1,allon=False)
        sp['cover_nocam']=dict(sp['cover_cam'],cam=False)
        for k in range(5):
            sp[f'arg_{k}']=dict(base,kick="Scienze umane · Argomenti",title="Gli argomenti di oggi",tfs=64,cards=[("",x) for x in C.ARGOMENTI],numbered=True,active=(k-1 if k else None),cam=False,page=2)
        slides.render(sp,'sc')
        print(len(sp),'schermate',NP,'pagine')
    else:
        for k in sys.argv[1:]: print(k,piece_clip(k))
