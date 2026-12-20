import os, json, subprocess, shutil, wave, math, numpy as np
from gfx import *
import slides as SL
from dati import *
WK='/home/user/w'; SRC=WK+'/mat/lez22.mp4'; OUT=WK+'/out'; os.makedirs(OUT,exist_ok=True)
SND='/home/user/Lezioni/kit/suoni/'; VOX=WK+'/vox/'
TR=json.load(open(WK+'/trasc.json'))
FPS=30
def run(cmd,**k):
    r=subprocess.run(cmd,capture_output=True,text=True,**k)
    if r.returncode: raise RuntimeError(' '.join(cmd[:6])+'\n'+r.stderr[-1500:])
    return r
def load_audio(path):
    a=subprocess.run(['ffmpeg','-v','error','-i',path,'-vn','-ac','2','-ar','48000','-f','f32le','-'],capture_output=True,check=True).stdout
    return np.frombuffer(a,np.float32).reshape(-1,2).copy()
def save_wav(path,x):
    x=np.clip(x,-1,1); y=(x*32767).astype(np.int16)
    w=wave.open(path,'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(48000); w.writeframes(y.tobytes()); w.close()
def lufs(x):
    p=OUT+'/_l.wav'; save_wav(p,x)
    r=subprocess.run(['ffmpeg','-nostats','-i',p,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr
    import re
    m=re.findall(r'I:\s+(-?[\d.]+) LUFS',r); return float(m[-1]) if m else -70
def fade_edges(x,ms=30):
    n=int(48*ms); x=x.copy()
    if len(x)>2*n:
        x[:n]*=np.linspace(0,1,n)[:,None]; x[-n:]*=np.linspace(1,0,n)[:,None]
    return x
JING={}
def jingle(n):
    if n not in JING: JING[n]=load_audio(SND+n+'.wav')
    return JING[n]
def mix(track,x,t,gain=1.0):
    i=int(round(t*48000)); j=i+len(x)
    if j>len(track): track=np.pad(track,((0,j-len(track)),(0,0)))
    track[i:j]+=x*gain; return track
# ----- video da stati -----
def frames_to_video(states,path,extra_bg=None,fade=True,fcol='black'):
    """states: list of (PIL RGB/RGBA image or png path, nframes). Scrive mp4 senza audio; se extra_bg overlay RGBA su sfondo animato."""
    d=path+'_f'; shutil.rmtree(d,ignore_errors=True); os.makedirs(d)
    lst=[];n=0;total=0
    for k,(im,nf) in enumerate(states):
        if nf<=0: continue
        p=f'{d}/{k:05d}.png'
        if isinstance(im,str): shutil.copy(im,p)
        else: im.save(p)
        lst.append((p,nf)); total+=nf
    with open(d+'/l.txt','w') as f:
        for p,nf in lst: f.write(f"file '{p}'\nduration {nf/FPS:.6f}\n")
        f.write(f"file '{lst[-1][0]}'\n")
    return d+'/l.txt',total
def encode(listf,total,out,bg=False,fadecol='black',audio_dur=None,crf=19):
    vf=f"fade=t=in:st=0:d=0.35:color={fadecol},fade=t=out:st={total/FPS-0.35:.3f}:d=0.35:color={fadecol},format=yuv420p"
    if bg:
        cmd=['ffmpeg','-v','error','-y','-stream_loop','-1','-i',WK+'/build/bg.mp4','-f','concat','-safe','0','-i',listf,'-filter_complex',
             f"[0:v][1:v]overlay=0:0:format=auto:shortest=1[o];[o]{vf}[v]",'-map','[v]']
    else:
        cmd=['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',listf,'-vf','fps=30,'+vf]
    cmd+=['-frames:v',str(total),'-r','30','-an','-c:v','libx264','-preset','veryfast','-crf',str(crf),'-g','60','-bf','2',out]
    run(cmd)
