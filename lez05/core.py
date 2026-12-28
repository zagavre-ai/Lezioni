import os,json,subprocess,hashlib,math,shutil
HERE=os.path.dirname(os.path.abspath(__file__))
SC='/tmp/claude-0/s/191182606196/scratchpad/'
W=SC+'w/'
OUT=SC+'build/'; os.makedirs(OUT+'pezzi',exist_ok=True); os.makedirs(OUT+'png',exist_ok=True)
KIT='/home/user/Lezioni/kit/'
FPS=30
def sh(cmd,check=True):
    r=subprocess.run(cmd,capture_output=True,text=True)
    if check and r.returncode: raise RuntimeError(' '.join(map(str,cmd))[:300]+'\n'+r.stderr[-1500:])
    return r
def dur(f): return float(sh(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]).stdout)
def nfr(sec): return max(1,round(sec*FPS))
MAN=OUT+'manifest.json'
def man():
    return json.load(open(MAN)) if os.path.exists(MAN) else {}
def reg(name,**kw):
    m=man(); m[name]=kw; json.dump(m,open(MAN,'w'),indent=1)
def x264(extra=None,crf=19):
    return ['-c:v','libx264','-preset','veryfast','-crf',str(crf),'-pix_fmt','yuv420p','-r','30','-g','60','-keyint_min','60','-sc_threshold','0','-maxrate','16M','-bufsize','32M']
def concat_png(seq,listf):
    """seq=[(png,nframes)] -> file lista concat; ritorna n. fotogrammi"""
    n=0
    with open(listf,'w') as f:
        for p,k in seq:
            f.write("file '%s'\nduration %.6f\n"%(p,k/FPS)); n+=k
        f.write("file '%s'\n"%seq[-1][0])
    return n
def finish_piece(name,kind,seq,audio_wav,bg='white',tondo=None,bgvideo=None,alpha=False,fades=None,crf=19):
    """Costruisce un pezzo: video (png in sequenza + eventuale bg video + tondo) + audio wav esattamente della stessa durata."""
    n=concat_png(seq,OUT+'pezzi/%s.lst'%name)
    D=n/FPS
    v=OUT+'pezzi/%s.mp4'%name; a=OUT+'pezzi/%s.wav'%name
    # audio: riempio/taglio alla durata esatta
    sh(['ffmpeg','-y','-v','error','-i',audio_wav,'-af','apad=whole_dur=%.6f,atrim=0:%.6f,aformat=sample_rates=48000:channel_layouts=stereo'%(D,D),'-c:a','pcm_s16le',a])
    inp=['-f','concat','-safe','0','-i',OUT+'pezzi/%s.lst'%name]
    if bgvideo: base=['-stream_loop','-1','-i',bgvideo]
    else: base=['-f','lavfi','-i','color=c=white:s=1920x1080:r=30']
    cmd=['ffmpeg','-y','-v','error']+base+inp
    fc=''
    if tondo: cmd+=['-i',tondo]
    # [0]=bg [1]=png [2]=tondo
    fc='[1:v]format=rgba,fps=30[s];[0:v][s]overlay=0:0:shortest=0[b]'
    if tondo: fc+=';[b][2:v]overlay=1539:152:shortest=0[o]'
    else: fc+=';[b]null[o]'
    cmd+=['-filter_complex',fc,'-map','[o]','-frames:v',str(n)]+x264(crf=crf)+['-an',v]
    sh(cmd)
    # primo/ultimo fotogramma (senza tondo, per le transizioni)
    reg(name,kind=kind,video=v,audio=a,frames=n,dur=D,first=seq[0][0],last=seq[-1][0],bg=bg)
    return D
