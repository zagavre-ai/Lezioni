import subprocess,os,json
FPS=30
LAST={}
def run(cmd):
    r=subprocess.run(cmd,capture_output=True,text=True)
    if r.returncode:raise RuntimeError(' '.join(cmd)[:300]+'\n'+r.stderr[-1500:])
def render_scene(out,dur,cam_lead=0.0,base=None,bgvideo=None,layers=(),cam=None,cam_t0=0.0,audios=(),dip='white',fin=0.5,fout=0.4,videoin=None):
    """out: prefisso (out.mp4 solo video, out.wav audio). layers: dict(png,t0,t1,fi,fo,up) ."""
    LAST['aud']=[(os.path.basename(a['path'])[:-4],a['t0']) for a in audios]
    N=int(round(dur*FPS));dur=N/FPS
    if os.path.exists(out+'.mp4') and os.path.exists(out+'.wav') and not os.environ.get('FORCE'):return dur
    cmd=['ffmpeg','-v','error','-y'];idx=0;fc=[];
    if videoin:
        cmd+=['-i',videoin];fc.append('[0:v]scale=1920:1080,fps=30,format=yuv420p[b0]')
    elif bgvideo:
        cmd+=['-stream_loop','-1','-t',f'{dur:.3f}','-i',bgvideo];fc.append('[0:v]format=yuv420p[b0]')
    else:
        cmd+=['-loop','1','-framerate','30','-t',f'{dur:.3f}','-i',base];fc.append('[0:v]format=yuv420p[b0]')
    idx=1;cur='b0'
    for k,L in enumerate(layers):
        cmd+=['-loop','1','-framerate','30','-t',f'{dur:.3f}','-i',L['png']]
        t0,t1=L['t0'],min(L.get('t1',dur),dur);fi=L.get('fi',0.3);fo=L.get('fo',0.0)
        f=f'[{idx}:v]format=rgba'
        if fi>0:f+=f',fade=t=in:st={t0:.3f}:d={fi:.3f}:alpha=1'
        if fo>0:f+=f',fade=t=out:st={t1-fo:.3f}:d={fo:.3f}:alpha=1'
        fc.append(f+f'[l{k}]')
        y=f"'{L['up']}*max(0,1-(t-{t0:.3f})/0.45)'" if L.get('up') else '0'
        fc.append(f"[{cur}][l{k}]overlay=x=0:y={y}:eval=frame:enable='between(t,{t0:.3f},{t1:.3f})':format=auto[o{k}]");cur=f'o{k}';idx+=1
    if cam:
        cmd+=['-ss',f'{cam_t0:.3f}','-t',f'{dur:.3f}','-i',cam];fc.append(f"[{idx}:v]format=yuv444p,setpts=PTS-STARTPTS,tpad=start_duration={cam_lead}:start_mode=clone[c]")
        fc.append(f"[{cur}][c]overlay=1428:148:shortest=0:format=auto[oc]");cur='oc';idx+=1
    fc.append(f"[{cur}]fade=t=in:st=0:d={fin}:color={dip},fade=t=out:st={dur-fout:.3f}:d={fout}:color={dip},format=yuv420p[vout]")
    aparts=[]
    for k,A in enumerate(audios):
        cmd+=['-i',A['path']];ms=int(A['t0']*1000);g=A.get('db',0)
        fc.append(f"[{idx}:a]aresample=48000,aformat=channel_layouts=mono,volume={g}dB{A.get('af','')},adelay={ms}[a{k}]");aparts.append(f'[a{k}]');idx+=1
    if aparts:
        fc.append(''.join(aparts)+f"amix=inputs={len(aparts)}:normalize=0:duration=longest,apad=whole_dur={dur:.3f},atrim=0:{dur:.3f}[aout]")
    else:
        fc.append(f"anullsrc=r=48000:cl=mono,atrim=0:{dur:.3f}[aout]")
    cmd+=['-filter_complex',';'.join(fc),'-map','[vout]','-frames:v',str(N),'-r','30','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-g','60','-x264-params','scenecut=0','-an',out+'.mp4','-map','[aout]','-c:a','pcm_s16le','-ar','48000','-ac','1',out+'.wav']
    run(cmd);return dur
