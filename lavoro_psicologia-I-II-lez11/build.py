# -*- coding: utf-8 -*-
import os, sys, json, subprocess, re, shutil
sys.path.insert(0,'/tmp/w/b')
import dati, dati2, dati3, htmlgen as H
from rend import rend
W='/tmp/w/b'; SRC='/tmp/w/lez11.mp4'; K='/home/user/Lezioni/kit'
VOX='/tmp/w/vox'; PH=W+'/ph'; SC=W+'/sc'; PNG=W+'/png'
for d in (PH,SC,PNG,VOX): os.makedirs(d,exist_ok=True)
VT={v['nome']:v['testo'] for v in json.load(open('/home/user/Lezioni/scambio/psicologia-I-II-lez11/testi_voci.json'))}
SEG=[(g['inizio'],g['fine']) for g in json.load(open('/tmp/w/trasc.json'))]
def sh(c,**k):
    r=subprocess.run(c,capture_output=True,text=True,**k)
    if r.returncode: print(' '.join(map(str,c))[:300]); print(r.stderr[-1500:]); raise SystemExit(1)
    return r
def dur(f): return float(sh(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]).stdout)
ENC=['-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-r','30','-g','60','-c:a','aac','-b:a','192k','-ar','48000','-ac','2']

# ---------- voci
def voce(n):
    """(percorso wav, durata, reale?)"""
    f=f'{VOX}/{n}.wav'
    if os.path.exists(f): return f, dur(f), True
    p=f'{PH}/{n}.wav'; d=round(len(VT[n].split())*0.40+0.5,2)
    if not os.path.exists(p): sh(['ffmpeg','-y','-v','error','-f','lavfi','-i',f'anullsrc=r=48000:cl=stereo','-t',str(d),p])
    return p, d, False
def frac(n,anchor):
    t=VT[n]; i=t.lower().find(anchor.lower())
    assert i>=0,(n,anchor)
    return i/len(t)

# ---------- ripartizione tempi del docente
def intervalli(a,b):
    segs=[s for s in SEG if s[0]>=a-0.02 and s[1]<=b+0.02]
    prev=[s[1] for s in SEG if s[1]<=a+0.02 and s[0]<a-0.02]; nxt=[s[0] for s in SEG if s[0]>=b-0.02 and s[1]>b+0.02]
    pre=min(0.6,(a-prev[-1]-0.1) if prev else 0.6); pre=max(pre,0.15)
    post=min(0.5,(nxt[0]-b-0.1) if nxt else 0.5); post=max(post,0.1)
    iv=[]; cur=max(0,a-pre)
    for i in range(1,len(segs)):
        g=segs[i][0]-segs[i-1][1]
        if g>2.0:
            iv.append((cur,segs[i-1][1]+0.5)); cur=segs[i][0]-0.5
    iv.append((cur,b+post)); return iv
def tmap(iv,t):
    o=0
    for s,e in iv:
        if t<s: return o
        if t<=e: return o+t-s
        o+=e-s
    return o

def concat_png(states,out):
    """states: [(png,durata)] -> file lista concat"""
    with open(out,'w') as f:
        for p,d in states: f.write(f"file '{p}'\nduration {d:.3f}\n")
        f.write(f"file '{states[-1][0]}'\n")

BG=W+'/bg.mp4'
def fondo():
    if not os.path.exists(BG):
        sh(['ffmpeg','-y','-v','error','-f','lavfi','-i','gradients=s=1920x1080:r=30:d=30:c0=0B1530:c1=17356E:c2=0B1530:c3=102651:x0=0:y0=0:x1=1920:y1=1080:speed=0.012:nb_colors=4','-c:v','libx264','-preset','veryfast','-crf','16','-pix_fmt','yuv420p',BG])
    return BG

def fadevf(total,color,i=0.4,o=0.4):
    return f"fade=t=in:st=0:d={i}:color={color},fade=t=out:st={total-o:.3f}:d={o}:color={color}"

VM={}
def scena(name, states, audio, total, bianca, tail_fade=True):
    for (w_,off_,g_,nm_) in audio:
        if nm_: VM[name]=(os.path.basename(w_)[:-4],off_,dur(w_))
    json.dump(VM,open(SC+'/vm_%s.json'%name,'w'))
    """states [(png,durata)], audio [(wav,offset,gain,norm)], total sec"""
    out=f'{SC}/{name}.mp4'
    lst=f'{SC}/{name}.txt'; concat_png(states,lst)
    inp=['-f','concat','-safe','0','-i',lst]
    if bianca: base=[]; v0=f"[0:v]fps=30,format=yuv420p,{fadevf(total,'white')}[v]"; ai=1
    else:
        base=['-stream_loop','-1','-i',fondo()]; ai=2
        v0=f"[0:v]fps=30,format=rgba[ov];[1:v]trim=duration={total:.3f},setpts=PTS-STARTPTS,format=yuv420p[bg];[bg][ov]overlay=shortest=0,format=yuv420p,{fadevf(total,'0B1530')}[v]"
    # nota: con fondo l'ordine degli input è concat(0), bg(1)
    ins=[]; fl=[]; lab=[]
    for k,(w,off,g,norm) in enumerate(audio):
        ins+=['-i',w]; i=ai+k
        f=f"[{i}:a]aformat=sample_rates=48000:channel_layouts=stereo"
        if norm: f+=",loudnorm=I=-16:TP=-1.5:LRA=11,aformat=sample_rates=48000:channel_layouts=stereo"
        f+=f",volume={g},afade=t=in:st=0:d=0.03,adelay={int(off*1000)}|{int(off*1000)}[a{k}]"
        fl.append(f); lab.append(f"[a{k}]")
    if audio: fl.append(''.join(lab)+f"amix=inputs={len(audio)}:normalize=0:duration=longest,atrim=0:{total:.3f},afade=t=out:st={total-0.05:.3f}:d=0.05[a]")
    cmd=['ffmpeg','-y','-v','error']+inp+base+ins+['-filter_complex',';'.join([v0]+fl),'-map','[v]']+(['-map','[a]'] if audio else [])+['-t',f'{total:.3f}']+ENC+[out]
    if not audio: cmd=cmd[:-len(ENC)-1]+ENC+[out]
    sh(cmd); return out

TR=K+'/suoni/trans.wav'; SND=lambda n:f'{K}/suoni/{n}.wav'
TL=[]  # (nome, durata)
def reg(name,f): TL.append((name,dur(f)))

# ---------- scene
def sc_sigla(path,name):
    out=f'{SC}/{name}.mp4'
    sh(['ffmpeg','-y','-v','error','-i',path,'-vf','scale=1920:1080,fps=30,format=yuv420p','-af','aformat=sample_rates=48000:channel_layouts=stereo']+ENC+[out]); reg(name,out)

def sc_cover():
    n='BENVENUTO'; w,d,_=voce(n); lead=1.0; total=lead+d+1.2
    aid=[frac(n,a) for a in ["che cos'è comunicare","Palo Alto","come comunicano le relazioni","mezzi di comunicazione"]]
    its=[(f'{PNG}/cop0.png',H.cover(False,lit=None),False)]+[(f'{PNG}/cop{i+1}.png',H.cover(False,lit=i),False) for i in range(4)]
    rend(its)
    t=[0]+[lead+f*d for f in aid]+[total]
    states=[(its[i][0],t[i+1]-t[i]) for i in range(5)]
    reg('COP',scena('COP',states,[(TR,0,0.8,False),(w,lead,1.0,True)],total,True))

PAG={}
for _k in range(0,5):
    for _t,_s,_l in dati.D[_k]['ev']:
        if _s not in PAG: PAG[_s]=len(PAG)+2
def pagina(s): return PAG[s]
def sc_docente(k):
    D=dati.D[k]; a,b=D['a'],D['b']; iv=intervalli(a,b)
    total=sum(e-s for s,e in iv); name=f'D0{k}'
    ev=D['ev']; items=[]
    if not ev: ev=[(a,'COVER',None)]
    states=[]; png={}
    for t,s,l in ev:
        key=f'{s}_{"n" if l is None else l}'
        p=f'{PNG}/s_{key}.png'
        if s=='COVER': items.append((p,H.cover(True),False))
        else:
            S=dati.S[s]; items.append((p,H.slide(S[1],S[2],l,pagina(s),S[3],sotto=dati.SOTTO.get(s,''),arg=S[0]),False))
        png[key]=p; states.append((tmap(iv,t),p))
    rend(items)
    st=[]
    for i,(t,p) in enumerate(states):
        e=states[i+1][0] if i+1<len(states) else total
        if e-t>0.02: st.append((p,e-t))
    # primo stato parte da 0
    if st: st[0]=(st[0][0],st[0][1]+states[0][0])
    out=f'{SC}/{name}.mp4'; lst=f'{SC}/{name}.txt'; concat_png(st,lst)
    srcl=f'{SC}/{name}_src.txt'
    with open(srcl,'w') as f:
        for st_,en_ in iv: f.write(f"file '{SRC}'\ninpoint {st_:.3f}\noutpoint {en_:.3f}\n")
    fl=["[0:v]fps=30,setpts=PTS-STARTPTS[vc]","[0:a]aresample=48000,asetpts=PTS-STARTPTS[ac]"]
    fl.append("[vc]crop=181:136:888:344,scale=412:309:flags=lanczos,unsharp=5:5:0.7:5:5:0,eq=contrast=1.04:saturation=1.06[cam]")
    fl.append(f"[1:v]fps=30,format=yuv420p[sl];[sl][cam]overlay=1428:148,{fadevf(total,'white')}[v]")
    fl.append(f"[ac]highpass=f=70,afftdn=nr=5:nf=-45,loudnorm=I=-16:TP=-1.5:LRA=11,aformat=sample_rates=48000:channel_layouts=stereo,afade=t=in:st=0:d=0.05,afade=t=out:st={total-0.08:.3f}:d=0.08[a]")
    sh(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',srcl,'-f','concat','-safe','0','-i',lst,'-filter_complex',';'.join(fl),'-map','[v]','-map','[a]','-t',f'{total:.3f}']+ENC+[out])
    reg(name,out); json.dump({'intervalli':iv,'a':a,'b':b},open(f'{SC}/{name}.json','w'))

def sc_titolo(n):
    p=f'{PNG}/tit{n}.png'; rend([(p,H.titolo(n,dati.ARGOMENTI[n-1]),True)])
    total=3.8; reg(f'T{n}',scena(f'T{n}',[(p,total)],[(TR,0,0.8,False),(SND('titolo'),0.7,0.9,False)],total,False))

def sc_voce_stati(name,vn,pngs_fn,anchors,lead=1.0,tail=1.4,jingle=None,hold=0.0,bianca=False,extra=None):
    """pngs_fn(k)->html for state k (1..len(anchors)); anchors in fraction"""
    w,d,_=voce(vn); total=lead+d+tail+hold
    its=[(f'{PNG}/{name}_{k}.png',pngs_fn(k),not bianca) for k in range(1,len(anchors)+1)]
    rend(its)
    t=[0]+[lead+f*d for f in anchors[1:]]+[lead+d+tail]
    states=[(its[i][0],t[i+1]-t[i]) for i in range(len(its))]
    if hold: states.append((its[-1][0] if not extra else extra,hold))
    au=[(TR,0,0.8,False),(w,lead,1.0,True)]+([(SND(jingle[0]),jingle[1],0.9,False)] if jingle else [])
    return states,au,total

def sc_approf(n):
    tit,items=dati3.AN[n]; vn=f'A{n}_APPROF'
    an=[frac(vn,a) for _,a in items]
    st,au,total=sc_voce_stati(f'AN{n}',vn,lambda k:H.approf(n,tit,[x for x,_ in items],k),an,lead=1.2)
    reg(f'AN{n}',scena(f'AN{n}',st,au,total,False))

def sc_mappa(n,name=None,tit=None):
    m=dati2.MAPPE[n]; vn=m['voce']; name=name or f'M{n}'
    an=[frac(vn,x[7]) for x in m['N']]
    N=len(m['N']); w,d,_=voce(vn); lead=1.0; hold=4.0
    # ultima voce -> mappa intera ferma 4 s
    its=[(f'{PNG}/{name}_{k}.png',H.mappa(m,k,k-1),False) for k in range(1,N+1)]
    fin=(f'{PNG}/{name}_fin.png',H.mappa(m,N,None),False); its.append(fin); rend(its)
    t=[0]+[lead+f*d for f in an[1:]]+[lead+d+0.3]
    st=[(its[i][0],t[i+1]-t[i]) for i in range(N)]+[(fin[0],hold)]
    total=lead+d+0.3+hold
    au=[(TR,0,0.8,False),(w,lead,1.0,True),(SND('repaso'),lead+d+0.4,0.5,False)]
    reg(name,scena(name,st,au,total,True))

def sc_pill(n):
    tit,lines=dati2.PILL[n]; vn=f'R{n}_RIPASSO'
    an=[frac(vn,a) for _,a in lines]; an[0]=0.0
    pl=[x for x,_ in lines]
    st,au,total=sc_voce_stati(f'P{n}',vn,lambda k:H.pill(tit,pl,k),an,lead=3.0,jingle=('repaso',0.4))
    reg(f'P{n}',scena(f'P{n}',st,au,total,False))

def sc_quiz(n,q):
    p=f'{PNG}/quiz{n}.png'; rend([(p,H.quiz(n,q['title'].split(' · ',1)[1]),True)])
    total=3.9; reg(f'Q{n}',scena(f'Q{n}',[(p,total)],[(SND('quiz'),0.5,1.0,False)],total,False))

def sc_gloss():
    vn='G_GLOSSARIO'; G=dati2.GLOSS
    an=[frac(vn,a) for _,_,a in G]; an[0]=0.0
    st,au,total=sc_voce_stati('G',vn,lambda k:H.gloss(G,k),an,lead=1.0)
    reg('G',scena('G',st,au,total,False))
def sc_riep():
    vn='RF_RIPASSO'; R=dati2.RIEP
    anc=["Primo argomento","Secondo argomento","Terzo argomento","Quarto argomento"]
    an=[frac(vn,a) for a in anc]; an[0]=0.0
    st,au,total=sc_voce_stati('RF',vn,lambda k:H.riep(k),an,lead=1.0,jingle=('repaso',0.2))
    reg('RF',scena('RF',st,au,total,False))
def sc_verifica():
    vn='V_VERIFICA'; w,d,_=voce(vn); p=f'{PNG}/ver.png'; rend([(p,H.verifica(),True)]); total=1.0+d+1.5
    reg('V',scena('V',[(p,total)],[(TR,0,0.8,False),(w,1.0,1.0,True)],total,False))
def sc_compiti():
    p0=f'{PNG}/cmp_intro.png'; rend([(p0,H.compiti_intro(),True)])
    reg('COMPI',scena('COMPI',[(p0,3.5)],[(SND('finale'),0,0.9,False)],3.5,False))
    vn='COMPITI'; w,d,_=voce(vn); lead=0.8
    anc=["Uno.","Due.","Tre.","Quattro.","Svolgi i compiti"]
    an=[frac(vn,a) for a in anc]; an[0]=0.0
    its=[(f'{PNG}/cmp_{k}.png',H.compiti(k) if k<4 else H.compiti(3,True),True) for k in range(5)]
    rend(its); total=lead+d+1.5
    t=[0]+[lead+f*d for f in an[1:]]+[total]
    st=[(its[i][0],t[i+1]-t[i]) for i in range(5)]
    reg('COMP',scena('COMP',st,[(TR,0,0.8,False),(w,lead,1.0,True)],total,False))

def sc_dend():
    sc_docente(5)

def final():
    names=[n for n,_ in TL]
    json.dump(TL,open(W+'/tl_durate.json','w'))
    with open(W+'/lista.txt','w') as f:
        for n,_ in TL: f.write(f"file '{SC}/{FILEMAP.get(n,n)}.mp4'\n")
FILEMAP={}

if __name__=='__main__':
    only=set(sys.argv[1:])
    def go(k,fn,*a):
        if not only or k in only: fn(*a)
    # ordine del video
    go('SIGLA',sc_sigla,'/home/user/Lezioni/scambio/mazzotti/sigle/Sigla_Psicologia_15s.mp4','SIGLA')
    go('COP',sc_cover)
    go('D00',sc_docente,0)
    for n in range(1,5):
        go(f'T{n}',sc_titolo,n); go(f'D0{n}',sc_docente,n); go(f'AN{n}',sc_approf,n); go(f'M{n}',sc_mappa,n); go(f'P{n}',sc_pill,n); go(f'Q{n}',sc_quiz,n,dati2.QUIZ[f'Q{n}'])
    go('G',sc_gloss); go('RF',sc_riep); go('M5',sc_mappa,5,'MF'); go('D05',sc_dend); go('V',sc_verifica)
    go('SIGLAF',sc_sigla,'/home/user/Lezioni/kit/sigle/Sigla_finale_5s_con_avviso_diritti.mp4','SIGLAF')
    go('COMP',sc_compiti)
