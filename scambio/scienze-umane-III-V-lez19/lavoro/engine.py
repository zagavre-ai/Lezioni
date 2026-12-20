import os, subprocess, shutil, json
import numpy as np
from PIL import Image
from common import *
WORK='/home/user/work/out'; os.makedirs(WORK,exist_ok=True)
SRC='/home/user/work/mat/lez.mp4'
CAMRECT=(848,336,185,139)   # x,y,w,h nella sorgente (4:3 centrato sul viso)
def sh(c,**k):
    r=subprocess.run(c,capture_output=True,text=True,**k)
    if r.returncode: raise RuntimeError(' '.join(map(str,c))[:300]+'\n'+r.stderr[-1500:])
    return r
def fa(t): return round(t*30)/30
class Intervals:
    def __init__(s,t0,t1,segs,maxgap=2.5,cuts=()):
        k=[];cur=fa(t0);prev=None
        for g in segs:
            if g['fine']<t0 or g['inizio']>t1: continue
            if prev is not None and g['inizio']-prev>maxgap:
                k.append((cur,fa(prev+0.5))); cur=fa(g['inizio']-0.5)
            prev=g['fine']
        k.append((cur,fa(t1)))
        for ca,cb in cuts:
            nk=[]
            for a,b in k:
                if cb<=a or ca>=b: nk.append((a,b)); continue
                if ca>a: nk.append((a,fa(ca)))
                if cb<b: nk.append((fa(cb),b))
            k=nk
        s.k=k
        s.len=sum(b-a for a,b in k)
    def out(s,t):
        o=0
        for a,b in s.k:
            if t<a: return o
            if t<=b: return o+t-a
            o+=b-a
        return o
class Scene:
    def __init__(s,name,dur,render,events=(),bg='white',audio=None,cam=None,cam_start=0.0,fin=0.3,fout=0.3,anim=True):
        s.name=name; s.dur=frames(dur)/30; s.render=render; s.events=sorted(set(events)); s.bg=bg
        s.audio=audio; s.cam=cam; s.cam_start=cam_start; s.fin=fin; s.fout=fout; s.anim=anim
def build_scene(sc,force=False):
    d=f'{WORK}/{sc.name}'; v=f'{d}.mp4'; wv=f'{d}.wav'
    if os.path.exists(v+'.ok') and not force: return v,wv
    shutil.rmtree(d,ignore_errors=True); os.makedirs(d)
    # breakpoints
    bps={0.0}
    for e in sc.events:
        bps.add(round(e,3))
        if sc.anim:
            for k in range(1,4): bps.add(round(e+k*0.0667,3))
    bps=sorted(t for t in bps if t<sc.dur)
    lst=[]
    for i,t in enumerate(bps):
        nt=bps[i+1] if i+1<len(bps) else sc.dur
        t0=frames(t)/30; t1=frames(nt)/30
        if t1<=t0: continue
        im=sc.render(t0)
        p=f'{d}/f{i:04d}.png'
        (im if sc.bg=='blue' else im.convert('RGB')).save(p,compress_level=1)
        lst.append((p,t1-t0))
    with open(f'{d}/l.txt','w') as f:
        for p,du in lst: f.write(f"file '{p}'\nduration {du:.5f}\n")
        f.write(f"file '{lst[-1][0]}'\n")
    cmd=['ffmpeg','-v','error','-y']
    cmd+=['-f','concat','-safe','0','-i',f'{d}/l.txt']; ni=1
    fc=[]
    if sc.bg=='blue':
        cmd+=['-stream_loop','-1','-i',f'{WORK}/bluebg.mp4']; 
        fc.append('[0:v]fps=30,format=rgba[ov]'); fc.append('[1:v]fps=30,format=yuv420p[bgv]'); fc.append('[bgv][ov]overlay=0:0:shortest=0:eof_action=pass,format=yuv420p[m]'); ni=2
    else:
        fc.append('[0:v]fps=30,format=yuv420p[m]')
    cur='[m]'
    if sc.cam:
        n=len(sc.cam.k)
        for a,b in sc.cam.k: cmd+=['-ss',f'{a:.4f}','-t',f'{b-a:.4f}','-i',SRC]
        ins=''.join(f'[{ni+i}:v]setpts=PTS-STARTPTS[c{i}];' for i in range(n))
        cc=''.join(f'[c{i}]' for i in range(n))
        x,y,w,h=CAMRECT
        fc.append(ins+f'{cc}concat=n={n}:v=1:a=0,crop={w}:{h}:{x}:{y},scale=412:309:flags=lanczos,unsharp=5:5:0.6,eq=contrast=1.04:saturation=1.08:brightness=0.01,setpts=PTS-STARTPTS+{sc.cam_start}/TB[cam]')
        fc.append(f'{cur}[cam]overlay=1428:148:eof_action=pass:enable=\'gte(t,{sc.cam_start})\'[o]'); cur='[o]'
    fl=''
    if sc.fin: fl+=f'fade=t=in:st=0:d={sc.fin}:color=0x0B1530,'
    if sc.fout: fl+=f'fade=t=out:st={sc.dur-sc.fout:.3f}:d={sc.fout}:color=0x0B1530,'
    fc.append(f'{cur}{fl}trim=duration={sc.dur:.4f},setpts=PTS-STARTPTS[vout]')
    cmd+=['-filter_complex',';'.join(fc),'-map','[vout]','-an','-c:v','libx264','-preset','veryfast','-crf',('22' if sc.cam else '20'),'-pix_fmt','yuv420p','-r','30','-g','60','-video_track_timescale','30000',v]
    sh(cmd)
    a=np.zeros((frames(sc.dur)*1600,2),np.float32)
    if sc.audio is not None:
        n=min(len(a),len(sc.audio)); a[:n]+=sc.audio[:n]
    save_wav(wv,a); open(v+'.ok','w').write('1')
    shutil.rmtree(d,ignore_errors=True)
    return v,wv
def make_bluebg(sec=30):
    out=f'{WORK}/bluebg.mp4'
    if os.path.exists(out): return
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
    base=np.zeros((H,W,3),np.float32)
    t=yy/H
    top=np.array([11,21,48],np.float32); bot=np.array([20,48,105],np.float32)
    base=top[None,None,:]*(1-t[...,None]*0.8)+bot[None,None,:]*(t[...,None]*0.8)
    blobs=[(0.2,0.3,520,(40,100,190),1),(0.75,0.65,640,(30,80,170),2),(0.5,0.9,460,(60,130,215),3),(0.9,0.15,380,(35,90,180),1)]
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','14','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
    n=sec*30
    for i in range(n):
        ph=2*np.pi*i/n
        f=base.copy()
        for k,(bx,by,r,col,sp) in enumerate(blobs):
            cx=W*bx+260*np.sin(ph*sp+k); cy=H*by+160*np.cos(ph*sp*1+k*1.7)
            x0,x1=int(max(cx-r,0)),int(min(cx+r,W)); y0,y1=int(max(cy-r,0)),int(min(cy+r,H))
            if x1<=x0 or y1<=y0: continue
            dd=np.sqrt((xx[y0:y1,x0:x1]-cx)**2+(yy[y0:y1,x0:x1]-cy)**2)/r
            a=np.clip(1-dd,0,1)**2*0.55
            f[y0:y1,x0:x1]+= (np.array(col,np.float32)-f[y0:y1,x0:x1])*a[...,None]
        p.stdin.write(np.clip(f,0,255).astype(np.uint8).tobytes())
    p.stdin.close(); p.wait()
