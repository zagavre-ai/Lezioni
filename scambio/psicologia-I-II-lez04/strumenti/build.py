# montaggio: pezzi video (x264 crf19 veryfast 30fps) + traccia audio unica, poi mux. Parametrico sulle durate delle voci.
import os,sys,json,shutil,subprocess,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));sys.path.insert(0,LES:='/home/user/Lezioni/scambio/psicologia-I-II-lez04')
from common import *
import lez,voci,mappe,scena as S,slide_html as H
os.makedirs(W+'/pc',exist_ok=True)
SRC=M+'/lezione.mp4'
DARK='#0A1330'
# ---------- audio del docente pulito (-16 LUFS), una volta sola
def clean():
    f=W+'/clean.wav'
    if os.path.exists(f):return rdwav(f)
    sh(['ffmpeg','-v','error','-y','-i',M+'/orig.wav','-af','highpass=f=80,afftdn=nr=8:nf=-45','-ar','48000',W+'/c0.wav'])
    r=sh(['ffmpeg','-i',W+'/c0.wav','-af','loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json','-f','null','-']).stderr
    j=json.loads(r[r.rfind('{'):r.rfind('}')+1])
    af='loudnorm=I=-16:TP=-1.5:LRA=11:measured_I=%s:measured_TP=%s:measured_LRA=%s:measured_thresh=%s:offset=%s:linear=true'%(j['input_i'],j['input_tp'],j['input_lra'],j['input_thresh'],j['target_offset'])
    sh(['ffmpeg','-v','error','-y','-i',W+'/c0.wav','-af',af,'-ar','48000','-ac','1',f])
    return rdwav(f)
class P:
    def __init__(s,name,dur,bg,kind,audio=None,**k):
        s.name=name;s.N=fr(dur);s.bg=bg;s.kind=kind;s.audio=audio or [];s.k=k;s.code=k.get('code')
PIECES=[]
def add(*a,**k):p=P(*a,**k);PIECES.append(p);return p
def snd(n,gain=1.0):return rdwav(ROOT+'/kit/suoni/%s.wav'%n)*gain
# ---------- encoder di un pezzo
ENC=['-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-r','30','-g','60','-bf','2','-an','-video_track_timescale','15360']
def fades(p,cin,cout):
    f=[]
    if cin:f.append('fade=t=in:st=0:d=0.3:color=%s'%cin)
    if cout:f.append('fade=t=out:st=%.4f:d=0.3:color=%s'%(p.N/30-0.3,cout))
    return ','.join(f)
def encode(p,cin,cout,out):
    ff=fades(p,cin,cout);vf=(',' +ff) if ff else ''
    k=p.k
    if p.kind=='states':
        lst=W+'/pc/%s.txt'%p.name;L=[]
        for png,n in k['states']:L.append("file '%s'\nduration %.5f"%(png,n/30))
        L.append("file '%s'"%k['states'][-1][0]);open(lst,'w').write('\n'.join(L))
        cmd=['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',lst]
        if k.get('cam') is not None:
            a=k['cam'];cmd+=['-ss','%.5f'%a,'-t','%.5f'%(p.N/30+0.2),'-i',SRC,'-loop','1','-framerate','30','-i',W+'/mask.png']
            fc=('[0:v]fps=30,format=yuv420p[b];[1:v]fps=30,crop=184:138:874:343,scale=412:309:flags=lanczos,hqdn3d=1.5:1.5:3:3,cas=0.35,format=yuva420p[c];'
                '[2:v]format=gray[m];[c][m]alphamerge[cm];[b][cm]overlay=1428:148:shortest=0,trim=end_frame=%d,setpts=PTS-STARTPTS,format=yuv420p%s[v]')%(p.N,vf)
            cmd+=['-filter_complex',fc,'-map','[v]']
        else:
            cmd+=['-vf','fps=30,trim=end_frame=%d,setpts=PTS-STARTPTS,format=yuv420p%s'%(p.N,vf)]
    elif p.kind=='frames':
        cmd=['ffmpeg','-v','error','-y','-framerate',str(k['fps']),'-i',k['dir']+'/%05d.jpg','-vf','fps=30,tpad=stop_mode=clone:stop=%d,trim=end_frame=%d,setpts=PTS-STARTPTS,format=yuv420p%s'%(p.N,p.N,vf)]
    elif p.kind=='clip':
        cmd=['ffmpeg','-v','error','-y','-i',k['path'],'-vf','fps=30,scale=1920:1080,trim=end_frame=%d,setpts=PTS-STARTPTS,format=yuv420p%s'%(p.N,vf)]
    sh(cmd+ENC+[out])
def build_video(only=None):
    outs=[]
    for i,p in enumerate(PIECES):
        o=W+'/pc/%s.mp4'%p.name;outs.append(o)
        if os.path.exists(o+'.ok') and not os.environ.get('FORCE'):continue
        prev=PIECES[i-1] if i else None;nxt=PIECES[i+1] if i+1<len(PIECES) else None
        col=lambda a,b:(DARK if (a.bg=='d' and b.bg=='d') else '#FFFFFF')
        encode(p,col(prev,p) if prev else None,col(p,nxt) if nxt else None,o);open(o+'.ok','w').write('1')
        print('pezzo',p.name,p.N,flush=True)
    return outs
def audio_track():
    tot=sum(p.N for p in PIECES)*SPF;mix=np.zeros(tot+SR,np.float32);pos=0;tl=[]
    for i,p in enumerate(PIECES):
        tl.append([p.code or p.name,round(pos/SR,3),round(p.N/30,3)])
        for off,x,g in [(a[0],a[1],a[2] if len(a)>2 else 1.0) for a in p.audio]:
            s=pos+int(off*SR);e=min(s+len(x),pos+p.N*SPF)
            if s<pos:x=x[pos-s:];s=pos
            mix[s:s+len(x[:e-s])]+=x[:e-s]*g
        # trans.wav ad ogni cambio di pezzo (a cavallo del confine, nel silenzio dei bordi)
        if i>0:
            t=snd('trans',0.9);s=pos-int(0.3*SR);mix[s:s+len(t)]+=t
        pos+=p.N*SPF
    return mix[:tot],tl
