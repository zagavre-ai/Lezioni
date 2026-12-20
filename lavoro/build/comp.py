from lib import *
SRC=W+'/video.mp4'; PROF_WAV=W+'/prof_clean.wav'
SND=REPO+'/kit/suoni'
CAM_FILTER='crop=180:135:859:343,scale=412:309:flags=lanczos,unsharp=5:5:0.8:3:3:0.0,eq=contrast=1.04:saturation=1.05,format=rgba'
def mask_png():
    p=B+'/mask_cam.png'
    if not os.path.exists(p):
        from PIL import ImageDraw
        m=Image.new('L',(412*4,309*4),0); ImageDraw.Draw(m).rounded_rectangle([0,0,412*4-1,309*4-1],radius=14*4,fill=255)
        m=m.resize((412,309),Image.LANCZOS); m.save(p)
    return p
def afilters(events, total):
    """events: (file, start, gain, ss, t). ritorna (inputs, filter, label)"""
    ins=[];fl=[];lab=[]
    for i,(f,st,g,ss,t) in enumerate(events):
        ins+=['-i',f]
        c=f'[{{i}}:a]'
        ch=f'aresample=48000,aformat=channel_layouts=stereo'
        if ss or t: ch=f'atrim=start={ss or 0}'+(f':duration={t}' if t else '')+',asetpts=PTS-STARTPTS,'+ch
        ch+=f',volume={g},adelay={int(st*1000)}|{int(st*1000)}'
        fl.append((ch,i))
    return ins,fl
def compose(name, total, bg, cam=None, layer=None, prevpng=None, events=(), dissolve=0.4, out=None):
    """bg: mp4 opaco di fondo (stati) oppure ('loop',file) per fondo animato; layer: .mov con alpha sopra il fondo;
    cam: (ss, t) intervallo del video sorgente per il riquadro; events: audio. out: .mkv"""
    out=out or f'{OUT}/{name}.mkv'
    args=[];fc=[];n=0
    if isinstance(bg,tuple): args+=['-stream_loop','-1','-t',f'{total:.3f}','-i',bg[1]]
    else: args+=['-i',bg]
    cur='[0:v]'; n=1
    if layer: args+=['-i',layer]; fc.append(f'{cur}[{n}:v]overlay=0:0:format=auto[v{n}]'); cur=f'[v{n}]'; n+=1
    if cam:
        if cam[0]=='clip':
            args+=['-i',cam[1],'-i',mask_png()]
            fc.append(f'[{n}:v]format=rgba,setpts=PTS-STARTPTS[c{n}]'); fc.append(f'[c{n}][{n+1}:v]alphamerge[cm{n}]')
        else:
            ss,t=cam; args+=['-ss',f'{ss:.3f}','-t',f'{t:.3f}','-i',SRC,'-i',mask_png()]
            fc.append(f'[{n}:v]{CAM_FILTER},setpts=PTS-STARTPTS[c{n}]'); fc.append(f'[c{n}][{n+1}:v]alphamerge[cm{n}]')
        fc.append(f'{cur}[cm{n}]overlay=1428:148:eof_action=repeat:format=auto[v{n}]'); cur=f'[v{n}]'; n+=2
    if prevpng and dissolve>0:
        args+=['-loop','1','-t',f'{dissolve:.3f}','-i',prevpng]
        fc.append(f'[{n}:v]format=rgba,fade=t=out:st=0:d={dissolve:.3f}:alpha=1[pf{n}]')
        fc.append(f'{cur}[pf{n}]overlay=0:0:eof_action=pass:format=auto[v{n}]'); cur=f'[v{n}]'; n+=1
    fc.append(f'{cur}format=yuv420p,fps=30[vout]')
    # audio
    labs=[]
    for i,(f,st,g,ss,t) in enumerate(events):
        args+=['-i',f]
        ch=f'aresample=48000,aformat=channel_layouts=stereo'
        if ss or t: ch=f'atrim=start={ss or 0}'+(f':duration={t}' if t else '')+',asetpts=PTS-STARTPTS,'+ch
        ch+=f',volume={g},adelay={int(round(st*1000))}|{int(round(st*1000))}'
        fc.append(f'[{n}:a]{ch}[a{n}]'); labs.append(f'[a{n}]'); n+=1
    if labs: fc.append(''.join(labs)+f'amix=inputs={len(labs)}:normalize=0:duration=longest,apad=whole_dur={total:.3f},atrim=0:{total:.3f}[aout]')
    else: fc.append(f'anullsrc=r=48000:cl=stereo,atrim=0:{total:.3f}[aout]')
    ff(args+['-filter_complex',';'.join(fc),'-map','[vout]','-map','[aout]','-t',f'{total:.3f}','-c:v','libx264','-preset','ultrafast','-crf','14','-r','30','-c:a','pcm_s16le','-ar','48000',out])
    return out
def last_frame(mkv, png):
    ff(['-sseof','-0.12','-i',mkv,'-frames:v','1',png]); return png
def dark_loop():
    p=B+'/bgloop.mp4'
    if os.path.exists(p): return p
    H,Wd=270,480; yy,xx=np.mgrid[0:H,0:Wd].astype(np.float32)
    base=np.zeros((H,Wd,3),np.float32); base[:]=(11,21,48)
    pr=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{Wd}x{H}','-r','30','-i','-','-vf','scale=1920:1080:flags=bicubic,noise=alls=3:allf=t','-c:v','libx264','-preset','veryfast','-crf','10','-pix_fmt','yuv420p',p],stdin=subprocess.PIPE)
    for f in range(300):
        a=2*np.pi*f/300; fr=base.copy()
        for k,(cx,cy,r,col,ph) in enumerate([(0.2,0.3,0.40,(32,96,175),0),(0.8,0.7,0.45,(40,70,150),2),(0.55,0.15,0.30,(255,230,0),4)]):
            x0=Wd*(cx+0.12*np.sin(a+ph)); y0=H*(cy+0.15*np.cos(a*1+ph))
            g=np.exp(-(((xx-x0)**2+(yy-y0)**2)/(2*(r*H*0.9)**2))); amp=0.30 if k<2 else 0.045
            fr+=g[...,None]*amp*(np.array(col,np.float32)-base[0,0])
        pr.stdin.write(np.clip(fr,0,255).astype(np.uint8).tobytes())
    pr.stdin.close(); pr.wait(); return p
