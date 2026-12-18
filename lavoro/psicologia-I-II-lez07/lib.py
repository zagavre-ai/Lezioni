# -*- coding: utf-8 -*-
import sys,os,json,subprocess,hashlib,re,math;sys.path.insert(0,'/tmp/w/b')
import numpy as np
from PIL import Image
W='/tmp/w';FPS=30
for d in ['vox','vox_ph','sc','png/bl','au','g/h']: os.makedirs(f'{W}/{d}',exist_ok=True)
def dur(f): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
def norm(s): return re.sub(r'[^a-zàèéìòù0-9 ]','',s.lower().replace("'",' ').replace('’',' '))
def words_of(wav):
    """parole con tempi (sherpa), uniche per file; cache json"""
    j=wav.replace('.wav','_w.json')
    if os.path.exists(j): return json.load(open(j))
    subprocess.run(['python3',f'{W}/trascrivi.py',wav,wav.replace('.wav','_tr')],check=True,capture_output=True)
    S=json.load(open(wav.replace('.wav','_tr.json')));out=[];cur=None
    for sg in S:
        for t,p in sg['parole']:
            if p.startswith(' ') or cur is None:
                if cur: out.append(cur)
                cur=[t,p.strip()]
            else: cur[1]+=p
    if cur: out.append(cur)
    out=[[t,norm(w)] for t,w in out if norm(w).strip()]
    json.dump(out,open(j,'w'));return out
def voice(name,text):
    """(wav, durata, parole|None). Usa vox/NAME.wav se c'è, altrimenti segnaposto muto."""
    f=f'{W}/vox/{name}.wav'
    if os.path.exists(f): return f,dur(f),words_of(f),True
    n=len(text.split());d=n/2.5+0.6;p=f'{W}/vox_ph/{name}.wav'
    if not os.path.exists(p): subprocess.run(['ffmpeg','-v','error','-y','-f','lavfi','-i',f'anullsrc=r=48000:cl=mono','-t',f'{d:.2f}',p],check=True)
    return p,d,None,False
def find_times(words,phrases,total,text=None):
    """istante di inizio di ogni frase (ricerca sequenziale delle prime parole); senza voce: ripartizione uniforme"""
    if not words:
        return [total*i/len(phrases) for i in range(len(phrases))]
    toks=[w for t,w in words];T=[t for t,w in words];cur=0;out=[]
    for ph in phrases:
        key=norm(ph).split()[:3];best=None
        for i in range(cur,len(toks)-len(key)+1):
            if toks[i:i+len(key)]==key: best=i;break
        if best is None: # tolleranza: prima parola
            for i in range(cur,len(toks)):
                if toks[i]==key[0]: best=i;break
        if best is None: best=cur
        out.append(T[best]);cur=best+1
    return out
def frames(t): return int(round(t*FPS))
def blend(a,b,k,N,key):
    f=f'{W}/png/bl/{key}_{k}.png'
    if not os.path.exists(f):
        x=Image.open(a).convert('RGBA');y=Image.open(b).convert('RGBA')
        X=np.asarray(x,dtype=np.float32);Y=np.asarray(y,dtype=np.float32);al=(k+1)/(N+1)
        px=X.copy();px[...,:3]*=X[...,3:]/255;py=Y.copy();py[...,:3]*=Y[...,3:]/255
        o=px*(1-al)+py*al;A=o[...,3:];rgb=np.where(A>0,o[...,:3]/np.maximum(A/255,1e-6),0)
        Image.fromarray(np.concatenate([np.clip(rgb,0,255),A],-1).astype(np.uint8),'RGBA').save(f)
    return f
def seq_list(kf,NF,out,ndis_default=6):
    """kf: [(tempo_s, png, ndis)] ordinato; scrive lista concat; ritorna out"""
    kf=sorted(kf,key=lambda x:x[0]);seq=[kf[0][1]]*NF
    for i,(t,png,nd) in enumerate(kf):
        st=max(0,frames(t)-2);a=kf[i-1][1] if i>0 else png
        for k in range(st,NF): seq[k]=png
        if i>0 and nd>0:
            key=hashlib.md5((a+png).encode()).hexdigest()[:10]
            for q in range(nd):
                if st+q<NF: seq[st+q]=blend(a,png,q,nd,key)
    o=[];k=0
    while k<NF:
        j=k
        while j+1<NF and seq[j+1]==seq[k]: j+=1
        o.append(f"file '{seq[k]}'\nduration {(j-k+1)/FPS:.6f}");k=j+1
    o.append(f"file '{seq[-1]}'");open(out,'w').write('\n'.join(o));return out
def mix(parts,total,out):
    """parts: [(wav,start_s,gain_db)] -> stereo 48k lungo total"""
    cmd=['ffmpeg','-v','error','-y'];fc=[]
    for i,(w,s,g) in enumerate(parts):
        cmd+=['-i',w];fc.append(f'[{i}:a]aresample=48000,aformat=channel_layouts=stereo,volume={g}dB,adelay={int(s*1000)}|{int(s*1000)}[a{i}]')
    fc.append(''.join(f'[a{i}]' for i in range(len(parts)))+f'amix=inputs={len(parts)}:normalize=0:duration=longest,apad,atrim=0:{total:.4f}[o]')
    cmd+=['-filter_complex',';'.join(fc),'-map','[o]','-ar','48000','-ac','2','-c:a','pcm_s16le',out];subprocess.run(cmd,check=True)
def render(jobs):
    json.dump(jobs,open(f'{W}/g/m.json','w'));subprocess.run(['node',f'{W}/render.js',f'{W}/g/m.json'],check=True)
def scene_white(name,lst,audio,NF):
    out=f'{W}/sc/{name}.mkv'
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',lst,'-i',audio,'-map','0:v','-map','1:a','-r','30','-frames:v',str(NF),'-vf','format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','14','-c:a','pcm_s16le',out],check=True);return out
def scene_blue(name,lst,audio,NF):
    out=f'{W}/sc/{name}.mkv'
    subprocess.run(['ffmpeg','-v','error','-y','-stream_loop','-1','-i',f'{W}/g/bg.mp4','-f','concat','-safe','0','-i',lst,'-i',audio,'-filter_complex','[0:v][1:v]overlay=format=auto,format=yuv420p[o]','-map','[o]','-map','2:a','-r','30','-frames:v',str(NF),'-c:v','libx264','-preset','veryfast','-crf','14','-c:a','pcm_s16le',out],check=True);return out
