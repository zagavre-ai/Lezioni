# -*- coding: utf-8 -*-
from common import *
PD=OUT+'/pieces'; os.makedirs(PD,exist_ok=True)
VENC=['-c:v','libx264','-preset','ultrafast','-crf','14','-pix_fmt','yuv420p','-r','30']
def done(name): return os.path.exists(PD+'/%s.ok'%name)
def mark(name,d): open(PD+'/%s.ok'%name,'w').write(str(d))
def frames_dur(d): return fr(d)/FPS
def silent(d,path):
    ff(['-f','lavfi','-i','anullsrc=r=48000:cl=stereo','-t','%.4f'%d,'-c:a','pcm_s16le',path])
def fit_audio(src,d,path,lead=0.0,gain_db=0.0,extra=None):
    """voce con lead-in di silenzio, esattamente d secondi; extra=[(wav,t0,gain_db)] mixati"""
    ins=['-i',src] if src else ['-f','lavfi','-i','anullsrc=r=48000:cl=stereo']
    fc='[0:a]aresample=48000,aformat=channel_layouts=stereo,adelay=%d|%d,volume=%.1fdB[v]'%(int(lead*1000),int(lead*1000),gain_db)
    labs=['[v]']
    for i,(w,t0,g) in enumerate(extra or []):
        ins+=['-i',w]; fc+=';[%d:a]aresample=48000,aformat=channel_layouts=stereo,adelay=%d|%d,volume=%.1fdB[x%d]'%(i+1,int(t0*1000),int(t0*1000),g,i); labs.append('[x%d]'%i)
    fc+=';%samix=inputs=%d:normalize=0,apad,atrim=0:%.4f,afade=t=out:st=%.4f:d=0.03[a]'%(''.join(labs),len(labs),d,d-0.03)
    ff(ins+['-filter_complex',fc,'-map','[a]','-c:a','pcm_s16le','-t','%.4f'%d,path])
def white_piece(name,states,d,audio_wav):
    """states=[(png,t0)] opachi; video MKV + WAV"""
    if done(name): return
    d=frames_dur(d)
    lst=PD+'/%s.txt'%name
    with open(lst,'w') as f:
        for i,(p,t) in enumerate(states):
            nxt=states[i+1][1] if i+1<len(states) else d
            f.write("file '%s'\nduration %.4f\n"%(p,max(0.034,nxt-t)))
        f.write("file '%s'\n"%states[-1][0])
    ff(['-f','concat','-safe','0','-i',lst,'-vf','fps=30,format=yuv420p,fade=t=in:st=0:d=0.3','-t','%.4f'%d]+VENC+[PD+'/%s.mkv'%name])
    sh(['cp',audio_wav,PD+'/%s.wav'%name]); mark(name,d)
def blue_piece(name,states,d,audio_wav,bgoff=0):
    if done(name): return
    d=frames_dur(d); lst=PD+'/%s.txt'%name
    with open(lst,'w') as f:
        for i,(p,t) in enumerate(states):
            nxt=states[i+1][1] if i+1<len(states) else d
            f.write("file '%s'\nduration %.4f\n"%(p,max(0.034,nxt-t)))
        f.write("file '%s'\n"%states[-1][0])
    ff(['-stream_loop','-1','-ss',str(bgoff%30),'-i',B+'/bg_blu.mp4','-f','concat','-safe','0','-i',lst,'-filter_complex',
        '[1:v]fps=30,format=rgba,fade=t=in:st=0:d=0.4:alpha=1[o];[0:v]fps=30[b];[b][o]overlay=format=auto,format=yuv420p[v]','-map','[v]','-t','%.4f'%d]+VENC+[PD+'/%s.mkv'%name])
    sh(['cp',audio_wav,PD+'/%s.wav'%name]); mark(name,d)
def prof_piece(name,clip,states,d):
    """states=[(png,t_local)] schermate del prof; cam clip e audio puliti da prep"""
    if done(name): return
    d=frames_dur(d); dx=0.2
    ins=[];fc=[]
    n=len(states)
    for i,(p,t) in enumerate(states):
        nxt=states[i+1][1] if i+1<n else d
        L=(nxt-t)+dx+0.1 if i+1<n else d-t+dx+0.1
        if i==0: L=nxt+dx+0.1 if n>1 else d+0.2
        ins+=['-loop','1','-framerate','30','-t','%.3f'%L,'-i',p]
    cam=n; ins+=['-i',OUT+'/prof/%s_cam.mkv'%clip,'-loop','1','-i',B+'/mask.png']
    prev='0:v'
    for i in range(1,n):
        off=states[i][1]-dx/2
        fc.append('[%s][%d:v]xfade=transition=fade:duration=%.2f:offset=%.3f[x%d]'%(prev if i==1 else 'x%d'%(i-1),i,dx,off,i))
    last='0:v' if n==1 else 'x%d'%(n-1)
    fc.append('[%d:v]format=yuva420p,setpts=PTS[c0];[%d:v]format=gray[m];[c0][m]alphamerge[cm]'%(cam,cam+1))
    fc.append('[%s]format=yuv420p[sl];[sl][cm]overlay=1428:148:shortest=0,fps=30,format=yuv420p,trim=duration=%.4f[v]'%(last,d))
    ff(ins+['-filter_complex',';'.join(fc),'-map','[v]','-t','%.4f'%d]+VENC+[PD+'/%s.mkv'%name])
    sh(['cp',OUT+'/prof/%s.wav'%clip,PD+'/%s_full.wav'%name]) if False else None
    mark(name,d)
