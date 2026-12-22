import os, json, re, subprocess, math, wave
B='/tmp/claude-0/s/891877534189/scratchpad/b/'; Wd='/tmp/claude-0/s/891877534189/scratchpad/w/'
KIT='/home/user/Lezioni/kit/'
OUT=B+'clips/'; os.makedirs(OUT,exist_ok=True); os.makedirs(B+'png',exist_ok=True); os.makedirs(B+'vox',exist_ok=True); os.makedirs(B+'ph',exist_ok=True)
VT={v['nome']:v['testo'] for v in json.load(open(Wd+'testi_voci.json'))}
def sh(c,**k):
    r=subprocess.run(c,capture_output=True,text=True,**k)
    if r.returncode: raise RuntimeError(' '.join(map(str,c))[:300]+'\n'+r.stderr[-1500:])
    return r
def dur(f): return float(sh(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]).stdout)
SENT=lambda t: re.split(r'(?<=[.:?!])\s+',t)
def voice(name):
    """-> (wav path, durata, vera?)"""
    p=B+'vox/%s.wav'%name
    if os.path.exists(p): return p,dur(p),True
    ph=B+'ph/%s.wav'%name
    if not os.path.exists(ph):
        d=len(VT[name].split())/2.45+0.4
        sh(['ffmpeg','-v','error','-y','-f','lavfi','-i','anullsrc=r=48000:cl=stereo','-t','%.2f'%d,ph])
    return ph,dur(ph),False
_AW={}
def vtime(name,charpos):
    """secondi dall'inizio della voce a cui comincia il carattere charpos del testo"""
    t=VT[name]; p,d,real=voice(name)
    jp=B+'vox/%s.json'%name
    if real and os.path.exists(jp):
        if name not in _AW:
            W=[]
            for sg in json.load(open(jp)):
                for tt,w in sg['parole']:
                    if w.startswith(' ') or not W: W.append([tt,w.strip()])
                    else: W[-1][1]+=w
            _AW[name]=[x for x in W if re.search(r'\w',x[1])]
        W=_AW[name]; nw=len(t[:charpos].split()); idx=min(int(round(nw/max(1,len(t.split()))*len(W))),len(W)-1)
        return max(0,W[idx][0]-0.08)
    return d*charpos/max(1,len(t))
def sent_times(name,groups,lead):
    """tempo di inizio di ogni gruppo di frasi, in secondi dall'inizio della scena (voce parte a `lead`)"""
    t=VT[name]; S=SENT(t); p,d,real=voice(name)
    ch=[len(s)+1 for s in S]; tot=sum(ch); out=[]; k=0
    cum=0
    starts=[]
    for c in ch: starts.append(cum); cum+=c
    for n in groups:
        out.append(lead+vtime(name,starts[k])); k+=n
    return out,lead+d
def png(img,name):
    p=B+'png/%s.png'%name; img.save(p); return p
def concat_list(states,path):
    with open(path,'w') as f:
        for p,d in states:
            f.write("file '%s'\nduration %.4f\n"%(p,d))
        f.write("file '%s'\n"%states[-1][0])
ENC=['-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-r','30','-c:a','aac','-b:a','192k','-ar','48000','-ac','2']
VOXGAIN={}
def gain_for(path):
    """guadagno costante per portare il parlato a -16 LUFS"""
    if path in VOXGAIN: return VOXGAIN[path]
    r=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',path,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr
    m=re.findall(r'I:\s+(-?[\d.]+) LUFS',r); g=-16-float(m[-1]) if m and float(m[-1])>-69 else 0.0
    VOXGAIN[path]=max(-20,min(30,g)); return VOXGAIN[path]
def tailopt(D):
    N=int(math.ceil(D*30-1e-6)); return ['-frames:v',str(N),'-t','%.5f'%(N/30)]
def audio_graph(items,D,first_idx):
    """items: [(input_index, delay_s, gain_db, kind)] -> filtro che dà [aout] lungo D"""
    parts=[];labs=[]
    for k,(ix,dl,g,kind) in enumerate(items):
        f='[%d:a]aformat=sample_rates=48000:channel_layouts=stereo'%ix
        if kind=='voce': f+=',afade=t=in:d=0.03,areverse,afade=t=in:d=0.03,areverse'
        if kind=='trans': f+=',atrim=0:1.3,afade=t=out:st=0.7:d=0.6'
        f+=',volume=%.2fdB'%g
        if dl>0: f+=',adelay=%d|%d'%(dl*1000,dl*1000)
        parts.append(f+'[a%d]'%k); labs.append('[a%d]'%k)
    parts.append(''.join(labs)+'amix=inputs=%d:normalize=0:duration=longest,apad=whole_dur=%.3f,atrim=0:%.3f,afade=t=in:d=0.02,afade=t=out:st=%.3f:d=0.05[aout]'%(len(labs),D+0.2,D+0.2,D-0.05))
    return ';'.join(parts)
def render_overlay(name,states,D,voices=(),jingles=(),trans=True,bg=True,cam=None,fade=True):
    """scena a schede su sfondo blu animato. states [(png,dur)], voices [(path,delay)], jingles [(path,delay,gain)]"""
    o=OUT+name+'.mp4'
    if os.path.exists(o): return o
    lst=B+'png/%s.txt'%name; concat_list(states,lst)
    cmd=['ffmpeg','-v','error','-y','-stream_loop','-1','-i',B+'bg_blue.mp4','-f','concat','-safe','0','-r','30','-i',lst]
    ai=2; items=[]
    if trans:
        cmd+=['-i',KIT+'suoni/trans.wav']; items.append((ai,0,-8,'trans')); ai+=1
    for p,dl in voices:
        cmd+=['-i',p]; items.append((ai,dl,gain_for(p),'voce')); ai+=1
    for p,dl,g in jingles:
        cmd+=['-i',p]; items.append((ai,dl,g,'j')); ai+=1
    if not items:
        cmd+=['-f','lavfi','-i','anullsrc=r=48000:cl=stereo']; items.append((ai,0,0,'j'))
    fg='[0:v]trim=0:%.3f,setpts=PTS-STARTPTS[bg];[1:v]format=rgba,setpts=PTS-STARTPTS[fg];[bg][fg]overlay=eof_action=repeat,fps=30,fade=t=in:d=0.3,fade=t=out:st=%.3f:d=0.3,format=yuv420p[v];'%(D,D-0.3)+audio_graph(items,D,0)
    sh(cmd+['-filter_complex',fg,'-map','[v]','-map','[aout]',]+tailopt(D)+ENC+[o])
    return o
