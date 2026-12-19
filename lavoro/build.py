# -*- coding: utf-8 -*-
import os, sys, json, re, subprocess, math
from lib import *
import spec
VOX=WD+'vox/'; os.makedirs(VOX,exist_ok=True); os.makedirs(WD+'asr',exist_ok=True)
SRC=[f for f in os.listdir('/tmp/w/video') if f.endswith('.mp4')][0]; SRC='/tmp/w/video/'+SRC
VT={v['nome']:v['testo'] for v in json.load(open(WD+'testi_voci.json'))}
STATE=json.load(open(WD+'state.json')) if os.path.exists(WD+'state.json') else {}
# ---------------- voci
def voice(name):
    """(wav, durata, reale)"""
    p=VOX+name+'.wav'
    if os.path.exists(p): return p,dur(p),True
    ph=WD+'vox_ph_%s.wav'%name; d=max(2.0,len(VT[name].split())*0.43)
    if not os.path.exists(ph) or abs(dur(ph)-d)>0.05:
        subprocess.run(['ffmpeg','-v','error','-y','-f','lavfi','-t','%.2f'%d,'-i','anullsrc=r=48000:cl=stereo',ph],check=True)
    return ph,d,False
def asr_tokens(name):
    j=WD+'asr/%s.json'%name
    if not os.path.exists(j):
        subprocess.run([sys.executable,'/home/user/Lezioni/kit/tools/trascrivi.py',VOX+name+'.wav',WD+'asr/'+name],check=True,capture_output=True)
    return json.load(open(j))
def unit_times(name,units):
    """inizio (s) di ogni unità di testo (lista di frammenti in ordine), con il tempo reale se la voce c'è"""
    wav,d,real=voice(name)
    tot=sum(len(u) for u in units); cum=0; fr=[]
    for u in units: fr.append(cum/tot); cum+=len(u)
    if not real: return [f*d for f in fr],d
    toks=[]
    for s in asr_tokens(name):
        for t,w in s['parole']: toks.append((t,len(w.strip())))
    if not toks: return [f*d for f in fr],d
    T=sum(l for _,l in toks) or 1; c=0; cs=[]
    for t,l in toks: cs.append((c/T,t)); c+=l
    out=[]
    for f in fr:
        t=next((t for cf,t in cs if cf>=f-1e-9),toks[-1][0]); out.append(max(0,t-0.1))
    out[0]=0.0
    return out,d
def prep_voice(name):
    """voce normalizzata a -16 LUFS se reale"""
    wav,d,real=voice(name)
    if not real: return wav
    o=WD+'vox_n_%s.wav'%name
    if not os.path.exists(o) or os.path.getmtime(o)<os.path.getmtime(wav):
        subprocess.run(['ffmpeg','-v','error','-y','-i',wav,'-af','loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000','-ac','2',o],check=True)
    return o
# ---------------- pezzi del prof
SIL=[]
cur=None
for l in open(WD+'sil.txt'):
    m=re.search(r'silence_(start|end): ([\d.]+)',l)
    if not m: continue
    if m.group(1)=='start': cur=float(m.group(2))
    elif cur is not None: SIL.append((cur,float(m.group(2)))); cur=None
def kept_ranges(t0,t1):
    """tagli delle pause oltre 2,5 s -> circa 1 s (solo nel silenzio)"""
    cuts=[]
    for a,b in SIL:
        if b-a>2.5 and a>t0+0.5 and b<t1-0.5: cuts.append((a+0.85,b-0.15))
    r=[];s=t0
    for a,b in cuts: r.append((s,a)); s=b
    r.append((s,t1)); return r,cuts
def mapper(ranges):
    def m(t):
        o=0
        for a,b in ranges:
            if t<a: return o
            if t<=b: return o+t-a
            o+=b-a
        return o
    return m
def prof_audio_cam(name,t0,t1):
    r,cuts=kept_ranges(t0,t1); out=WD+'clips/cam_%s.mkv'%name
    fc=[];n=len(r);inp=[]
    for i,(a,b) in enumerate(r):
        inp+=['-ss','%.3f'%a,'-t','%.3f'%(b-a),'-i',SRC,'-ss','%.3f'%a,'-t','%.3f'%(b-a),'-i',WD+'prof.wav']
        fc.append("[%d:v]setpts=PTS-STARTPTS,crop=178:134:907:345,scale=412:309:flags=lanczos,unsharp=5:5:0.6:3:3:0.0,eq=contrast=1.04:saturation=1.05,fps=30[v%d]"%(2*i,i))
        fc.append("[%d:a]asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st=%.3f:d=0.02[a%d]"%(2*i+1,max(0,b-a-0.02),i))
    fc.append(''.join('[v%d][a%d]'%(i,i) for i in range(n))+'concat=n=%d:v=1:a=1[v][a]'%n)
    cmd=['ffmpeg','-v','error','-y']+inp+['-filter_complex',';'.join(fc),'-map','[v]','-map','[a]','-c:v','libx264','-preset','veryfast','-crf','10','-pix_fmt','yuv444p','-c:a','pcm_s16le','-ar','48000',out]
    subprocess.run(cmd,check=True)
    return out,r,cuts
def log_cut(tag,t0s,t1s,cuts):
    STATE.setdefault('tagli',{})[tag]={'inizio':t0s,'fine':t1s,'pause_accorciate':[(round(a,2),round(b,2)) for a,b in cuts]}
def prof_clip(key,screens_png):
    """screens_png: [(png_base, [(png_lit,t_in,t_out)...], t_start, t_end)] tempi nel video originale"""
    t0s,t1s=spec.PIECES[key]; t0=t0s-0.25; t1=t1s+0.3
    out=WD+'clips/prof_%s.mkv'%key
    cam,r,cuts=prof_audio_cam(key,t0,t1); log_cut(key,t0s,t1s,cuts)
    m=mapper(r); D=sum(b-a for a,b in r)
    # stati: intervalli con immagine già composta (base + card accesa)
    pts={0.0,D}
    segs=[]
    for base,lits,ts,te in screens_png:
        a=0.0 if ts<=t0 else m(ts); b=D if te>=t1 else m(te); segs.append((base,lits,a,b)); pts|={a,b}
        for png,li,lo in lits: pts|={m(li),min(m(lo),b)}
    pts=sorted(p for p in pts if 0<=p<=D); lines=[]; last=None
    for x,y in zip(pts,pts[1:]):
        if y-x<1/60: continue
        mid=(x+y)/2
        sc=[s for s in segs if s[2]<=mid<s[3]]
        if not sc: sc=[segs[-1]]
        base,lits,a,b=sc[0]; lit=[l for l in lits if m(l[1])<=mid<m(l[2])]
        key_=os.path.basename(base)+(os.path.basename(lit[0][0]) if lit else '')
        p=WD+'png/st_%s.png'%hashlib.md5(key_.encode()).hexdigest()[:10]
        if not os.path.exists(p):
            im=Image.open(base).convert('RGBA')
            if lit: im.alpha_composite(Image.open(lit[0][0]))
            im.convert('RGB').save(p)
        lines.append((p,y-x))
    with open(WD+'clips/st_%s.txt'%key,'w') as f:
        for p,d in lines: f.write("file '%s'\nduration %.4f\n"%(p,d))
        f.write("file '%s'\n"%lines[-1][0])
    cmd=['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',WD+'clips/st_%s.txt'%key,'-i',cam,'-filter_complex',
      "[0:v]fps=30,format=yuv420p[b];[b][1:v]overlay=x=1428:y=148:eof_action=pass,fade=t=in:st=0:d=0.2:color=white,fade=t=out:st=%.3f:d=0.25:color=white[v];[1:a]aformat=sample_rates=48000:channel_layouts=stereo[a]"%(D-0.25),
      '-map','[v]','-map','[a]','-t','%.3f'%D,'-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-r','30','-g','60','-c:a','pcm_s16le','-ar','48000',out]
    subprocess.run(cmd,check=True)
    return out,D,cam
def split_screen(cards,lits,ts,te,probe):
    """divide una schermata se le card non entrano: la seconda parte riparte dall'ultima card già mostrata (mai card sola)"""
    n=len(cards); k=n
    while k>1 and not probe(cards[:k]): k-=1
    if k==n or n==1: return [(cards,lits,ts,te)]
    # primo gruppo: card 0..k-1 ; finisce quando si accende la card k
    tk=[li for ci,li,lo in lits if ci==k][0]
    first=(cards[:k],[x for x in lits if x[0]<k],ts,tk)
    rest_cards=cards[k-1:]; rest=[(ci-(k-1),li,lo) for ci,li,lo in lits if ci>=k]
    return [first]+split_screen(rest_cards,rest,tk,te,probe)
def screen_pngs(key,page0,aidx):
    res=[];page=page0
    probe_im=new(); pd=ImageDraw.Draw(probe_im)
    def probe(cards): return 290+sum(card_h(pd,c)+22 for c in cards)<=965
    flat=[]
    for (title,cards,kw,ts,te,lits) in spec.SCREENS[key]:
        for (c,l,a,b) in split_screen(cards,lits,ts,te,probe): flat.append((title,c,kw,a,b,l))
    for i,(title,cards,kw,ts,te,lits) in enumerate(flat):
        im,y=base_white('Argomento %d'%aidx,title,page,tsize=60)
        im.alpha_composite(cam_frame()); chips(im,'Parole chiave',kw)
        ys=[];yy=y
        for c in cards:
            ys.append(yy); h=draw_card(im,80,yy,c,'dim'); yy+=h+22
        assert yy<=975,(key,i,yy)
        bp=WD+'png/s_%s_%d.png'%(key,i); im.save(bp)
        L=[]
        for ci,li,lo in lits:
            lay=new('t'); draw_card(lay,80,ys[ci],cards[ci],'lit'); lp=WD+'png/l_%s_%d_%d.png'%(key,i,ci); lay.save(lp); L.append((lp,li,lo))
        res.append((bp,L,ts,te)); page+=1
    return res,page
