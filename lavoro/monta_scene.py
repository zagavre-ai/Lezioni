# Compone i segmenti mkv delle schede non-prof (video + audio) e li salva in W/sc/seg_<id>.mkv
import json,os,subprocess,sys,wave,numpy as np
from scene import *
from PIL import Image
SR=48000
def rd(f):
    c=['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-']
    return np.frombuffer(subprocess.run(c,capture_output=True).stdout,np.float32)
def audio_scena(sc,dur):
    n=int(round(dur*SR)); a=np.zeros(n,np.float32)
    for nome,t in sc['voce']:
        f=voce_wav(nome)
        if not f: continue
        x=rd(f); fd=int(0.03*SR); x=x.copy(); x[:fd]*=np.linspace(0,1,fd); x[-fd:]*=np.linspace(1,0,fd)
        i=int(t*SR); a[i:i+len(x)]+=x[:max(0,n-i)]
    for t,nm in sc['jingle']:
        x=rd(f'{SUONI}/{nm}'); i=int(float(t)*SR); a[i:i+len(x)]+=x[:max(0,n-i)]*0.8
    return a
def blendfile(a,b,k,n,tag):
    fn=f'{SC}/bl_{tag}_{k}.png'
    if not os.path.exists(fn):
        A=Image.open(a).convert('RGBA');B=Image.open(b).convert('RGBA');al=(k/(n+1));al=al*al*(3-2*al)
        Image.blend(A,B,al).save(fn)
    return fn
def segmento(sc,nome):
    out=f'{SC}/seg_{nome}.mkv'
    dur=fr(sc['dur']); nF=int(round(dur*FPS))
    ev=sorted(sc['stati'],key=lambda x:x[0])
    tl=[];pos=0;cur=ev[0][1]
    for k,(t,png) in enumerate(ev[1:]):
        d=0.22;nb=int(round(d*FPS));f0=max(pos,int(round(max(0,t-d/2)*FPS)))
        if f0+nb>=nF or png==cur: continue
        tl.append((cur,f0-pos))
        for j in range(1,nb+1): tl.append((blendfile(cur,png,j,nb,hname(cur,png)),1))
        cur=png;pos=f0+nb
    tl.append((cur,nF-pos))
    lst=f'{SC}/lst_{nome}.txt'
    with open(lst,'w') as fh:
        for p,n in tl:
            if n>0: fh.write(f"file '{p}'\nduration {n/FPS:.6f}\n")
        fh.write(f"file '{tl[-1][0]}'\n")
    a=audio_scena(sc,nF/FPS); wf=f'{SC}/a_{nome}.wav'
    w=wave.open(wf,'wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(a,-1,1)*32767).astype(np.int16).tobytes());w.close()
    if sc['bg']:
        cmd=['ffmpeg','-v','error','-y','-stream_loop','-1','-i',bg_blu(),'-f','concat','-safe','0','-i',lst,'-i',wf,
             '-filter_complex','[0:v]fps=30,format=rgba[b];[1:v]fps=30,format=rgba[t];[b][t]overlay=shortest=1,format=yuv420p[v]','-map','[v]','-map','2:a']
    else:
        cmd=['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',lst,'-i',wf,'-vf','fps=30,format=yuv420p','-map','0:v','-map','1:a']
    cmd+=['-frames:v',str(nF),'-r','30','-c:v','libx264','-preset','veryfast','-crf','16','-c:a','pcm_s16le','-ar','48000',out]
    r=subprocess.run(cmd,capture_output=True,text=True)
    if r.returncode: print(r.stderr[-800:]); raise SystemExit(1)
    return out,nF/FPS
if __name__=='__main__':
    S_=json.load(open(f'{W}/struttura.json')); P=S_['PAG']; SEQ=S_['SEQ']
    r=R(); res={}
    only=sys.argv[1:] 
    for parte,tipo,i in SEQ:
        key=f'{i}'
        if only and key not in only: continue
        if tipo in ('sigla','prof','fine'): continue
        if tipo=='cover': sc=scheda_cover(r,P)
        elif tipo=='titolo': sc=scheda_titolo(r,int(i[1:]))
        elif tipo=='ins': sc=scheda_ins(r,i,P)
        elif tipo=='ponte': sc=scheda_ponte(r)
        elif tipo=='mappa': sc=scheda_mappa(r,i,P)
        elif tipo=='pillola': sc=scheda_pillola(r,i,P,int(i[1:]))
        elif tipo=='quiz': sc=scheda_quiz(r,int(i[1:]))
        elif tipo=='spiegone': sc=scheda_spiegone(r,P)
        elif tipo=='glossario': sc=scheda_glossario(r,P)
        elif tipo=='ripasso': sc=scheda_ripasso(r,P)
        elif tipo=='mappafinale': sc=scheda_mappafinale(r,P)
        elif tipo=='verifica': sc=scheda_verifica(r)
        elif tipo=='compiti':
            sc0=scheda_compiti_intro(r); o,d=segmento(sc0,'CI'); print('CI',d)
            sc=scheda_compiti(r,P)
        nome=i if tipo!='ponte' else 'B1'
        o,d=segmento(sc,nome); print(nome,tipo,round(d,1),flush=True)
        json.dump({k:v for k,v in sc.items() if k!='stati'}|{'stati':[(t,p) for t,p in sc['stati']]},open(f'{SC}/sc_{nome}.json','w'))
    r.chiudi()
