# -*- coding: utf-8 -*-
import sys,os,json,subprocess,hashlib;sys.path.insert(0,'/tmp/w/b')
from g import *
import numpy as np
from PIL import Image
W='/tmp/w';FPS=30
P=json.load(open(f'{W}/pieces.json'))
def dur(f): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
def tmap(n,t):
    acc=0.0
    for a,b in P[n]:
        if t<=b: return acc+max(0,t-a)
        acc+=b-a
    return acc
# pagine: una per schermata unica, nell'ordine della lezione
ORDER=['cover']+[sid for n in ['intro','t1','t2a','t2b','t3a','t3b','t4','end'] for sid,_ in PEZZI[n] if sid!='cover']
PAGE={};
for s in ORDER:
    if s not in PAGE: PAGE[s]=len(PAGE)+1
def pk_of(sid): 
    a=SCR[sid][0]; return dict((x[0],x[2]) for x in ARG).get(a)
def state_png(sid,lit):
    f=f'{W}/png/sl_{sid}_{lit}.png'
    return f
def need_states():
    st=set()
    for n,L in PEZZI.items():
        for sid,lights in L:
            for t,i in lights: st.add((sid,i))
    return sorted(st)
def render_states():
    jobs=[]
    for sid,lit in need_states():
        p=f'{W}/g/h/sl_{sid}_{lit}.html'
        h=cover_html(True) if sid=='cover' else slide_html(sid,lit,PAGE[sid],True,pk_of(sid))
        open(p,'w').write(h);jobs.append({'html':p,'png':state_png(sid,lit)})
    json.dump(jobs,open(f'{W}/g/m.json','w'));subprocess.run(['node',f'{W}/render.js',f'{W}/g/m.json'],check=True)
def blend(a,b,k,N,key):
    f=f'{W}/png/bl/{key}_{k}.png'
    if not os.path.exists(f):
        os.makedirs(f'{W}/png/bl',exist_ok=True)
        x=np.asarray(Image.open(a).convert('RGB'),dtype=np.float32);y=np.asarray(Image.open(b).convert('RGB'),dtype=np.float32)
        al=(k+1)/(N+1);Image.fromarray((x*(1-al)+y*al).astype(np.uint8)).save(f)
    return f
def build(n):
    D=min(dur(f'{W}/pc/{n}.wav'),dur(f'{W}/pc/{n}_cam.mp4'));NF=int(D*FPS)
    kf=[] # (frame, png, ndissolve frames)
    prev=None;first=True
    for sid,lights in PEZZI[n]:
        for j,(t,i) in enumerate(lights):
            fr=0 if (first and j==0) else int(round(tmap(n,t)*FPS))
            png=state_png(sid,i)
            ndis=0 if (first and j==0) else (15 if (j==0) else 6)
            kf.append((fr,png,ndis));first=False
    # lista per frame
    seq=[None]*NF
    cur=kf[0][1]
    # dissolvenze: finestra [fr-3, fr-3+ndis)
    pts=sorted(kf)
    for k in range(NF): seq[k]=pts[0][1]
    for idx in range(len(pts)):
        fr,png,nd=pts[idx];a=pts[idx-1][1] if idx>0 else png
        st=max(0,fr-3)
        for k in range(st,NF): seq[k]=png
        if idx>0 and nd>0:
            key=hashlib.md5((a+png).encode()).hexdigest()[:10]
            for q in range(nd):
                if st+q<NF: seq[st+q]=blend(a,png,q,nd,key)
    # concat file
    lst=f'{W}/pc/{n}_seq.txt';out=[];k=0
    while k<NF:
        j=k
        while j+1<NF and seq[j+1]==seq[k]: j+=1
        out.append(f"file '{seq[k]}'\nduration {(j-k+1)/FPS:.6f}");k=j+1
    out.append(f"file '{seq[-1]}'");open(lst,'w').write('\n'.join(out))
    vf=f"[1:v]format=yuv444p,crop=412:309:0:0,format=yuva444p[c];[2:v]format=gray[m];[c][m]alphamerge[cm];[0:v][cm]overlay=1428:148:format=auto,format=yuv420p[o]"
    cmd=['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',lst,'-i',f'{W}/pc/{n}_cam.mp4','-loop','1','-framerate','30','-i',f'{W}/g/mask.png','-i',f'{W}/pc/{n}.wav',
         '-filter_complex',vf+f";[3:a]apad,atrim=0:{NF/FPS:.6f},pan=stereo|c0=c0|c1=c0[a]",'-map','[o]','-map','[a]','-r','30','-frames:v',str(NF),'-c:v','libx264','-preset','veryfast','-crf','14','-c:a','pcm_s16le',f'{W}/sc/{n}.mkv']
    os.makedirs(f'{W}/sc',exist_ok=True);r=subprocess.run(cmd,capture_output=True,text=True);print(n,NF,r.stderr[-300:])
if __name__=='__main__':
    if sys.argv[1]=='render': render_states()
    else:
        for n in sys.argv[1:]: build(n)
