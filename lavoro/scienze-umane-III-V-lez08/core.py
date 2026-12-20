# -*- coding: utf-8 -*-
import os, subprocess, math
from PIL import Image, ImageDraw
import lib
LAV='/home/user/lav/'; PX=LAV+'px/'; OUT=LAV+'out/'
FPS=30
def sh(cmd):
    r=subprocess.run(cmd,shell=isinstance(cmd,str),capture_output=True,text=True)
    if r.returncode: raise RuntimeError(r.stderr[-1500:])
    return r
def corner_png():
    p=PX+'corner.png'
    if not os.path.exists(p):
        m=Image.new('L',(412*4,309*4),255); d=ImageDraw.Draw(m); d.rounded_rectangle((0,0,412*4-1,309*4-1),14*4,fill=0)
        m=m.resize((412,309),Image.LANCZOS)
        im=Image.new('RGBA',(412,309),(247,248,250,255)); im.putalpha(m); im.save(p)
    return p
def save_state(img,name):
    p=PX+name+'.png'; img.convert('RGB').save(p) if img.mode!='RGBA' or name.startswith('w_') else img.save(p); return p
def make_list(states,N,name):
    """states [(t_sec,path)] -> file concat con durate in fotogrammi"""
    st=sorted(states,key=lambda x:x[0]); fr=[(round(t*FPS),p) for t,p in st]
    fr=[(f,p) for f,p in fr if f<N]
    lines=[]
    for i,(f,p) in enumerate(fr):
        nf=fr[i+1][0] if i+1<len(fr) else N
        if nf>f: lines+= [f"file '{p}'",f"duration {(nf-f)/FPS:.6f}"]
    lines.append(f"file '{fr[-1][1]}'")
    lp=PX+name+'.txt'; open(lp,'w').write('\n'.join(lines)); return lp
def piece(name,D,states,base='white',cam=None,audio=(),fin=0.5,fout=0.45,fade_in=True):
    """D secondi (arrotondato a fotogrammi). audio: [(path,t,gain_db)]. cam: clip 412x309 con audio proprio"""
    N=int(round(D*FPS)); D=N/FPS
    lp=make_list(states,N,'l_'+name)
    cmd=['ffmpeg','-v','error','-y']
    ins=[]
    if base=='blue':
        cmd+=['-f','lavfi','-i',f'gradients=s=1920x1080:c0=0B1530:c1=1B4A9A:c2=0B1530:x0=0:y0=0:x1=1920:y1=1080:speed=0.02:rate=30:nb_colors=3']
        cmd+=['-f','concat','-safe','0','-i',lp]; ins=['bg','ov']
    else:
        cmd+=['-f','concat','-safe','0','-i',lp]; ins=['ov']
    k=len(ins)
    if cam: cmd+=['-i',cam]; cam_i=k; k+=1; cmd+=['-i',corner_png()]; cor_i=k; k+=1
    aud=[]
    for p,t,g in audio: cmd+=['-i',p]; aud.append((k,t,g)); k+=1
    f=[]
    if base=='blue':
        f.append('[1:v]fps=30,format=rgba[ov];[0:v]fps=30,format=yuv420p[b];[b][ov]overlay=0:0:format=auto[v0]')
    else:
        f.append('[0:v]fps=30,format=yuv420p[v0]')
    cur='v0'
    if cam:
        f.append(f'[{cam_i}:v]fps=30,format=yuv420p[cam];[{cur}][cam]overlay=1428:148[v1];[{cor_i}:v]format=rgba[cm];[v1][cm]overlay=1428:148[v2]'); cur='v2'
    vf=[]
    if fade_in: vf.append(f'fade=t=in:st=0:d={fin}')
    if fout: vf.append(f'fade=t=out:st={D-fout:.3f}:d={fout}')
    f.append(f'[{cur}]'+(','.join(vf) if vf else 'null')+',format=yuv420p[vo]')
    al=[]
    if cam: al.append(f'[{cam_i}:a]aresample=48000,aformat=channel_layouts=stereo[a_c]'); an=['[a_c]']
    else: an=[]
    for j,(i,t,g) in enumerate(aud):
        al.append(f'[{i}:a]aresample=48000,aformat=channel_layouts=stereo,volume={g}dB,adelay={int(t*1000)}|{int(t*1000)}[a{j}]'); an.append(f'[a{j}]')
    if not an: al.append('anullsrc=r=48000:cl=stereo[a_m]'); mix='[a_m]'
    else:
        al.append(''.join(an)+f'amix=inputs={len(an)}:normalize=0:duration=longest,apad,atrim=0:{D:.4f},afade=t=out:st={D-0.03:.3f}:d=0.03[a_m]'); mix='[a_m]'
    fc=';'.join(f+al)
    out=OUT+name+'.mp4'
    cmd+=['-filter_complex',fc,'-map','[vo]','-map',mix,'-t',f'{D:.4f}','-r','30','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-ar','48000','-ac','2','-movflags','+faststart',out]
    sh(cmd); return out
def prof_clip(name,s,e):
    out=PX+'clip_'+name+'.mkv'
    vf="crop=185:139:847:338,scale=412:309:flags=lanczos,unsharp=5:5:0.7,eq=contrast=1.04:saturation=1.05:brightness=0.01"
    sh(['ffmpeg','-v','error','-y','-ss',f'{s}','-t',f'{e-s}','-i',LAV+'mat/video.mp4','-ss',f'{s}','-t',f'{e-s}','-i',LAV+'prof.wav',
        '-map','0:v','-map','1:a','-vf',vf,'-r','30','-c:v','libx264','-preset','veryfast','-crf','10','-pix_fmt','yuv444p','-c:a','pcm_s16le','-ar','48000',out])
    return out
