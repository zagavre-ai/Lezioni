import os, subprocess, json, re, shutil, glob
W='/home/user/lav'; K='/home/user/Lezioni/kit'
VOX=W+'/vox'; PH=W+'/vox_ph'; PIECES=W+'/pieces'; TMP=W+'/tmp'
for d in (VOX,PH,PIECES,TMP): os.makedirs(d,exist_ok=True)
SRC=W+'/mat/lez3.mp4'
PLACEHOLDERS=set()
def sh(c,**k):
    r=subprocess.run(c,shell=isinstance(c,str),capture_output=True,text=True,**k)
    if r.returncode: raise RuntimeError(c if isinstance(c,str) else ' '.join(c)+'\n'+r.stderr[-1500:])
    return r.stdout
def dur(f): return float(sh(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]).strip())
def voice(name,text=None):
    """(percorso, durata); se la voce Kore non c'è ancora crea un segnaposto muto della durata stimata"""
    p=f'{VOX}/{name}.wav'
    if os.path.exists(p): return p,dur(p)
    PLACEHOLDERS.add(name)
    from voci import V
    n=len((text or V[name]).split()); d=round(n/2.45+0.5,2)
    p=f'{PH}/{name}.wav'
    if not os.path.exists(p): sh(['ffmpeg','-y','-v','error','-f','lavfi','-i',f'anullsrc=r=48000:cl=stereo','-t',str(d),p])
    return p,dur(p)
def sentences(text):
    return [s.strip() for s in re.split(r'(?<=[.!?])\s+',text) if s.strip()]
def sent_times(name,text):
    """inizio (s) di ogni frase dentro la voce: silenzi reali se la voce c'è, altrimenti proporzionale ai caratteri"""
    ss=sentences(text); p,d=voice(name,text)
    if len(ss)==1: return [0.0],d
    if name not in PLACEHOLDERS:
        o=subprocess.run(['ffmpeg','-v','info','-i',p,'-af','silencedetect=n=-38dB:d=0.18','-f','null','-'],capture_output=True,text=True).stderr
        st=[float(x) for x in re.findall(r'silence_start: ([\d.]+)',o)]; en=[float(x) for x in re.findall(r'silence_end: ([\d.]+)',o)]
        gaps=[(s,e) for s,e in zip(st,en) if s>0.2 and e<d-0.15]
        if len(gaps)>=len(ss)-1:
            # prendo le (n-1) pause piu lunghe, in ordine di tempo
            top=sorted(sorted(gaps,key=lambda g:g[0]-g[1])[:len(ss)-1])
            return [0.0]+[round(e-0.05,3) for s,e in top],d
    tot=sum(len(s) for s in ss); t=0; out=[]
    for s in ss: out.append(round(t,3)); t+=d*len(s)/tot
    return out,d
def audio_mix(events,total,out,fade=0.03):
    """events: [(t, wav, gain_db)] -> wav stereo 48k lungo esattamente total"""
    ins=[];fl=[]
    for i,(t,f,g) in enumerate(events):
        ins+=['-i',f]
        d=dur(f)
        fl.append(f'[{i}:a]aformat=sample_rates=48000:channel_layouts=stereo,afade=t=in:d={fade},afade=t=out:st={max(0,d-fade):.3f}:d={fade},volume={g}dB,adelay={int(t*1000)}|{int(t*1000)}[a{i}]')
    if not events:
        sh(['ffmpeg','-y','-v','error','-f','lavfi','-i','anullsrc=r=48000:cl=stereo','-t',f'{total:.4f}',out]); return
    fl.append(''.join(f'[a{i}]' for i in range(len(events)))+f'amix=inputs={len(events)}:normalize=0:duration=longest,apad,atrim=0:{total:.4f}[o]')
    sh(['ffmpeg','-y','-v','error']+ins+['-filter_complex',';'.join(fl),'-map','[o]','-ar','48000','-ac','2',out])
FC={}
def enc(name,inputs,fc,vlabel,total,audio,fadecol='white',first=False,last=False,fin=0.35,fout=0.35):
    """inputs: argomenti -i ...; fc: filter_complex che produce [vlabel]; audio: wav (ultimo input aggiunto qui)"""
    N=int(round(total*30)); out=f'{PIECES}/{name}.mkv'
    ch=[]
    if name in FC: fadecol=FC[name]
    ci,co=(fadecol if isinstance(fadecol,tuple) else (fadecol,fadecol))
    if not first: ch.append(f'fade=t=in:st=0:d={fin}:color={ci}')
    if not last: ch.append(f'fade=t=out:st={N/30-fout:.3f}:d={fout}:color={co}')
    ch.append('format=yuv420p')
    ai=sum(1 for x in inputs if x=='-i')
    fcx=(fc+';' if fc else '')+f'[{vlabel}]'+','.join(ch)+'[vo]'
    sh(['ffmpeg','-y','-v','error']+inputs+['-i',audio,'-filter_complex',fcx,'-map','[vo]','-map',f'{ai}:a','-frames:v',str(N),
       '-c:v','libx264','-preset','veryfast','-crf','19','-g','60','-r','30','-c:a','pcm_s16le','-ar','48000','-ac','2','-t',f'{N/30:.4f}',out])
    return out
