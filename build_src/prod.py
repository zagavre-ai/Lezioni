import json, os, subprocess, shutil, re, wave, numpy as np, hashlib, difflib, unicodedata, glob
import render, lez
from voci import V
B=lez.B; W=lez.W; OUT=B+'/out'; KIT='/home/user/Lezioni/kit'
VOXD=W+'/vox'; os.makedirs(VOXD,exist_ok=True)
SND={k:f'{KIT}/suoni/{k}.wav' for k in ['titolo','repaso','quiz','trans','finale']}
def dur_of(p): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p],capture_output=True,text=True).stdout.strip())
def norm(w):
    w=unicodedata.normalize('NFD',w.lower()); w=''.join(c for c in w if unicodedata.category(c)!='Mn'); return re.sub(r'[^a-z0-9]','',w)
def est_dur(txt): return max(2.0,len(txt.split())/2.5+0.6)
def vox(name):
    """(path, durata, reale?)  reale = voce Kore arrivata dalla master"""
    p=f'{VOXD}/{name}.wav'
    if os.path.exists(p): return p,dur_of(p),True
    q=f'{VOXD}/_ph_{name}.wav'
    d=est_dur(V[name])
    if not os.path.exists(q) or abs(dur_of(q)-d)>0.05:
        with wave.open(q,'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(48000); w.writeframes(np.zeros(int(d*48000),np.int16).tobytes())
    return q,d,False
def asr_words(name):
    p=f'{VOXD}/{name}.wav'; c=f'{VOXD}/{name}.asr.json'
    if not os.path.exists(c):
        subprocess.run(['python3','/home/user/Lezioni/tools/trascrivi.py',p,f'{VOXD}/{name}.asr'],check=True,capture_output=True)
        os.replace(f'{VOXD}/{name}.asr.json',c)
    S=json.load(open(c)); W_=[]
    for s in S:
        cur=None
        for t,tok in s['parole']:
            if tok.startswith(' ') or cur is None:
                if cur: W_.append(cur)
                cur=[t,tok.strip()]
            else: cur[1]+=tok
        if cur: W_.append(cur)
    return [(t,norm(w)) for t,w in W_ if norm(w)]
def anchors(name, phrases):
    """istante (s) in cui la voce 'name' dice ciascuna frase (in ordine). Segnaposto: proporzionale ai caratteri."""
    p,d,real=vox(name); txt=V[name]
    if not real:
        out=[]
        for ph in phrases:
            i=txt.find(ph); i=0 if i<0 else i; out.append(round(0.15+(d-0.3)*i/len(txt),2))
        return out
    Wd=asr_words(name); toks=[w for _,w in Wd]; out=[]; start=0
    for ph in phrases:
        pw=[norm(x) for x in ph.split() if norm(x)][:4]
        best=(-1,start)
        for i in range(start,max(start,len(toks)-len(pw))+1):
            sc=sum(1 for a,b in zip(pw,toks[i:i+len(pw)]) if a==b or (len(a)>3 and difflib.SequenceMatcher(None,a,b).ratio()>0.8))
            if sc>best[0]: best=(sc,i)
        out.append(round(Wd[best[1]][0],2)); start=best[1]
    return out
_gain={}
def vgain(path):
    if path in _gain: return _gain[path]
    r=subprocess.run(['ffmpeg','-nostats','-i',path,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr
    m=re.findall(r'I:\s+(-?[\d.]+) LUFS',r); g=(-16-float(m[-1])) if m else 0; g=max(-12,min(20,g)) if m and float(m[-1])>-60 else 0
    _gain[path]=g; return g
def scena(nome, html, data, dur, voci=(), suoni=(), bed=True, bg='#ffffff', workers=3, fade=(0.35,0.35), kore_norm=True):
    """rende la scena e la salva come OUT/nome.mkv (1080p30, audio stereo 48k). voci: [(nomevoce, t)]. suoni: [(chiave|path, t, dB)]"""
    import hashlib
    kj=json.dumps([html,data,dur,[(v,t,os.path.getsize(vox(v)[0]),vox(v)[2]) for v,t in voci],list(suoni),bed,bg,fade],sort_keys=True,default=str)
    kh=hashlib.md5((kj+open(render.SC+html).read()+open(render.SC+'base.css').read()+open(render.SC+'lib.js').read()).encode()).hexdigest()
    outf=f'{OUT}/{nome}.mkv'; kf=f'{OUT}/{nome}.key'
    if os.path.exists(outf) and os.path.exists(kf) and open(kf).read().split('|')[0]==kh:
        return {'file':outf,'dur':dur,'meta':None,'nome':nome}
    od=f'{OUT}/{nome}_fr'; shutil.rmtree(od,ignore_errors=True)
    N,nr,meta=render.render_scene(html,data,dur,od,workers=workers)
    ins=[];fl=[];k=0
    for v,t in voci:
        p,d,real=vox(v); g=vgain(p) if real else 0
        ins+=['-i',p]; fl.append(f'[{k}:a]aresample=48000,volume={g:.2f}dB,afade=t=in:d=0.03,afade=t=out:st={max(0,d-0.04):.3f}:d=0.04,aformat=channel_layouts=stereo,adelay={int(t*1000)}|{int(t*1000)}[a{k}]'); k+=1
    for s,t,db in suoni:
        p=SND.get(s,s); ins+=['-i',p]; fl.append(f'[{k}:a]aresample=48000,aformat=channel_layouts=stereo,volume={db}dB,adelay={int(t*1000)}|{int(t*1000)}[a{k}]'); k+=1
    if bed:
        ins+=['-i',BED]; fl.append(f'[{k}:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:{dur:.3f}[a{k}]'); k+=1
    fl.append(''.join(f'[a{i}]' for i in range(k))+f'amix=inputs={k}:normalize=0:duration=longest,apad,atrim=0:{dur:.3f},alimiter=limit=0.9[a]')
    vf=f"fps=30,fade=t=in:st=0:d={fade[0]}:color={bg},fade=t=out:st={dur-fade[1]:.3f}:d={fade[1]}:color={bg},format=yuv420p"
    out=f'{OUT}/{nome}.mkv'
    subprocess.run(['ffmpeg','-v','error','-y']+ins+['-f','concat','-safe','0','-i',od+'/lista.txt','-filter_complex',f"[{k}:v]{vf}[v];"+';'.join(fl),'-map','[v]','-map','[a]','-r','30','-c:v','libx264','-preset','veryfast','-crf','14','-c:a','pcm_s16le','-t',f'{dur:.3f}',out],check=True)
    shutil.rmtree(od,ignore_errors=True); open(kf,'w').write(kh)
    return {'file':out,'dur':dur,'meta':meta,'nome':nome}
def make_bed():
    p=OUT+'/bed.wav'
    if not os.path.exists(p):
        sr=48000; t=np.arange(sr*600)/sr
        y=sum(np.sin(2*np.pi*f*t)*a for f,a in [(220,1),(329.6,.8),(440,.6),(554.4,.35)])*(0.6+0.4*np.sin(2*np.pi*0.12*t))
        y=y/np.abs(y).max()*10**(-33/20)   # -33 dBFS: sopra la soglia di silenzio (-45 dB)
        with wave.open(p,'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((y*32767).astype(np.int16).tobytes())
    return p
BED=make_bed()
