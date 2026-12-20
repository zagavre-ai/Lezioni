import sys,os,re,json,subprocess,difflib,wave,html as H
sys.path.insert(0,'/tmp/w/b')
from lib import *
from maps import MAPS,map_html,CSSM
from quiz import Q
VOX='/tmp/w/b/vox'; SND='/home/user/Lezioni/kit/suoni'; FPS=30
V=json.load(open('/tmp/w/b/testi_voci.json')); VT={v['nome']:v['testo'] for v in V}
TOPICS_T={1:"L'esperienza religiosa",2:"L'ebraismo",3:"Il cristianesimo",4:"L'islam",5:"L'induismo e il buddismo",6:"Il taoismo, il confucianesimo e lo shintoismo",7:"Le religioni tradizionali e i culti del cargo"}
def norm(w): return re.sub(r"[^a-zàèéìòù0-9]","",w.lower())
def vox_path(n):
    for suf in ('_R3','_R2',''):
        p=f'{VOX}/{n}{suf}.wav'
        if os.path.exists(p): return p
    return None
def vdur(n):
    p=vox_path(n)
    if p:
        w=wave.open(p);return w.getnframes()/w.getframerate()
    return len(VT[n].split())/2.5+0.5
def vwords(n):
    """tempi parola della voce reale (se trascritta) -> lista (t,parola)"""
    j=f'{VOX}/{n}.json'
    if os.path.exists(j):
        d=json.load(open(j));W=[]
        for s in d:
            cur=None
            for t,tok in s['parole']:
                if tok.startswith(' ') or cur is None:
                    if cur: W.append(cur)
                    cur=[t,tok.strip()]
                else: cur[1]+=tok
            if cur: W.append(cur)
        return W
    return None
def anchor_times(n,anchors):
    """istante (s, relativo alla voce) in cui la voce n pronuncia l'inizio di ciascuna ancora (sottostringa del testo)"""
    text=VT[n]; tw=text.split(); T=[norm(w) for w in tw]
    D=vdur(n); W=vwords(n)
    if W:
        A=[norm(w) for t,w in W]
        sm=difflib.SequenceMatcher(None,T,A,autojunk=False); mp={}
        for a,b,sz in sm.get_matching_blocks():
            for k in range(sz): mp[a+k]=W[b+k][0]
    else:
        mp={i:D*(i/len(tw))*0.96 for i in range(len(tw))}
    def at(i):
        j=i
        while j<len(tw) and j not in mp: j+=1
        if j in mp: return mp[j]-(0 if j==i else 0)
        j=i
        while j>=0 and j not in mp: j-=1
        return mp.get(j,0)
    out=[]
    for a in anchors:
        aw=[norm(w) for w in a.split()]
        pos=None
        for i in range(len(T)-len(aw)+1):
            if T[i:i+len(aw)]==aw: pos=i;break
        if pos is None: raise Exception(f'ancora non trovata {n}: {a}')
        out.append(max(0,at(pos)-0.08))
    return out
def sentences(n,skip=1):
    s=re.split(r'(?<=[.!?])\s+',VT[n]); return s[skip:]
def blue_white_logo(): return LOGO.replace('#2060AF','#FFFFFF')
DCSS="body{background:transparent!important}.logo svg{height:56px}"
def run(cmd): subprocess.run(cmd,check=True)
DRY=False
def scene(name,dur,bg,overlays,audio,fadein=0.35,fadeout=0.35,bgkind='png'):
    if DRY: return dict(name=name,mp4=f'{B}/seg/{name}.mp4',wav=f'{B}/seg/{name}.wav',dur=round(dur*FPS)/FPS)
    N=round(dur*FPS); D=N/FPS
    # sequenza di stati: (png, durata) senza sovrapposizioni
    ov=sorted(overlays,key=lambda o:o[1]); seq=[]; t=0.0
    base=f'{B}/png/TRANSP.png' if bg=='blue' else bg
    for i,(p,t0,t1) in enumerate(ov):
        t0=max(t0,t)
        if t0>t: seq.append((base,t0-t))
        nt=ov[i+1][1] if i+1<len(ov) else D
        nt=max(nt,t0+0.05); seq.append((p,nt-t0)); t=nt
    if t<D: seq.append((base,D-t))
    if not seq: seq=[(base,D)]
    lst=f'{B}/seg/{name}.txt'
    with open(lst,'w') as f:
        for p,d_ in seq: f.write(f"file '{p}'\nduration {d_:.4f}\n")
        f.write(f"file '{seq[-1][0]}'\n")
    if bg=='blue':
        inp=['-stream_loop','-1','-i',f'{B}/bgloop.mp4','-f','concat','-safe','0','-i',lst]
        fc='[0:v]trim=duration=%.3f,setpts=PTS-STARTPTS,format=yuv420p[bg0];[1:v]fps=30,format=rgba[ovl];[bg0][ovl]overlay=0:0:format=auto[last];'%(D+0.5)
        fc+=f'[last]fade=t=in:st=0:d={fadein},fade=t=out:st={D-fadeout:.3f}:d={fadeout},format=yuv420p[v]'
    else:
        inp=['-f','concat','-safe','0','-i',lst]
        fc=f'[0:v]fps=30,format=yuv420p,fade=t=in:st=0:d={fadein}:color=white,fade=t=out:st={D-fadeout:.3f}:d={fadeout}:color=white,format=yuv420p[v]'
    mp4=f'{B}/seg/{name}.mp4'
    run(['ffmpeg','-v','error','-y']+inp+['-filter_complex',fc,'-map','[v]','-frames:v',str(N),'-an','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-r',str(FPS),mp4])
    # audio
    ai=[];af=''
    for i,(w,t,g,md,fo) in enumerate(audio):
        ai+=['-i',w]
        c=f'[{i}:a]'
        if md: c+=f'atrim=0:{md},'
        c+=f'asetpts=PTS-STARTPTS,aformat=sample_fmts=fltp:sample_rates=48000:channel_layouts=stereo,afade=t=in:d=0.02,'
        if fo: c+=f'afade=t=out:st={(md or 1)-fo:.3f}:d={fo},'
        c+=f'volume={g},adelay={int(t*1000)}|{int(t*1000)}[a{i}];'
        af+=c
    af+=''.join(f'[a{i}]' for i in range(len(audio)))+f'amix=inputs={len(audio)}:normalize=0:duration=longest,apad=whole_dur={D:.4f},atrim=0:{D:.4f},afade=t=out:st={D-0.04:.3f}:d=0.04,aformat=sample_fmts=s16:sample_rates=48000:channel_layouts=stereo[o]'
    wav=f'{B}/seg/{name}.wav'
    run(['ffmpeg','-v','error','-y']+ai+['-filter_complex',af,'-map','[o]',wav])
    return dict(name=name,mp4=mp4,wav=wav,dur=D)
def voice_audio(n,t,gain=1.0):
    p=vox_path(n)
    if not p:  # segnaposto: leggero brusio per non lasciare la scheda muta
        p=f'{B}/seg/_ph_{n}.wav'
        if not os.path.exists(p): run(['ffmpeg','-v','error','-y','-f','lavfi','-i',f'anoisesrc=d={vdur(n):.2f}:c=pink:a=0.004','-ar','48000','-ac','2',p])
    return (p,t,gain,None,None)
TR=(f'{SND}/trans.wav',0,0.8,0.9,0.35)
def jingle(n,t,gain=0.8): return (f'{SND}/{n}.wav',t,gain,None,None)
# ---------------- pagine di testo su fondo blu (livello trasparente)
def dark_page(name,body):
    h=f'<div class=logo>{blue_white_logo()}</div>'+body
    p=write(name,h,"body{background:transparent!important;color:#fff}.logo svg{height:56px}"+DK)
    return p
DK='''
.eyebrow{position:absolute;left:120px;font-weight:700;font-size:28px;letter-spacing:5px;color:#FFE600;text-transform:uppercase}
.big{position:absolute;left:120px;right:120px;font-family:'Bricolage Grotesque';font-weight:800;color:#fff;line-height:1.08}
.dl{position:absolute;left:120px;right:120px;font-size:44px;line-height:1.35;font-weight:600;color:#fff;padding:14px 28px;border-radius:16px;border:4px solid transparent}
.dl.on{border-color:#FFE600;background:rgba(255,255,255,.12)}
.dl.dim{color:rgba(255,255,255,.35)}
.dcard{position:absolute;left:120px;right:120px;background:#fff;color:#0B1530;border-radius:26px;padding:40px 56px;font-size:46px;line-height:1.38;font-weight:600;box-shadow:0 20px 50px rgba(0,0,0,.35)}
.rights{position:absolute;left:0;right:0;bottom:36px;text-align:center;color:#fff;font-size:24px}
'''
def mk(name,html_body):
    p=dark_page(name,html_body); return dict(html=p,out=f'{B}/png/{name}.png',t=True)
JOBS=[]
def title_scene(k):
    nm=f'TIT{k}';JOBS.append(mk(nm,f'<div class=eyebrow style="top:360px">Argomento {k}</div><div class=big style="top:410px;font-size:96px">{H.escape(TOPICS_T[k])}</div>'))
    return nm
