import json,os
from lib import *
CUTS=json.load(open(B+'cuts.json'))
def intervals(a,b):
    """intervalli sorgente [a,b] senza le pause da accorciare"""
    iv=[];cur=a
    for s,e in CUTS:
        if e<=a or s>=b:continue
        if s>cur:iv.append((cur,min(s,b)))
        cur=max(cur,e)
    if cur<b:iv.append((cur,b))
    return iv
def mapper(iv):
    segs=[];o=0
    for s,e in iv:segs.append((s,e,o));o+=e-s
    def m(t):
        for s,e,o in segs:
            if t<=e:return o+max(0,t-s)
        return o
    return m,o
def build_piece(name,a,b,states,out,fin=0.3,fout=0.3):
    """states: [(t_sorgente_inizio, png)] ordinato; ritorna durata. Video 1920x1080 con webcam 4:3."""
    iv=intervals(a,b);m,T=mapper(iv)
    if os.path.exists(out):return T
    lst=B+'tmp/%s.txt'%name;os.makedirs(B+'tmp',exist_ok=True)
    L=[];ts=[m(max(t,a)) for t,_ in states]+[T];acc=0.0;fr=0
    for i,(t,p) in enumerate(states):
        d=ts[i+1]-ts[i]
        if d<=0.001:continue
        # fotogrammi interi, senza accumulare errore
        nf=max(1,round(ts[i+1]*30)-fr);fr+=nf
        sv=B+'tmp/%s_%d_%d.mp4'%(name,i,nf)
        if not os.path.exists(sv):
            sh(['ffmpeg','-y','-v','error','-loop','1','-framerate','30','-i',p,'-frames:v',str(nf),'-c:v','libx264','-preset','veryfast','-crf','16','-tune','stillimage','-pix_fmt','yuv420p','-r','30',sv])
        L.append("file '%s'"%sv)
    open(lst,'w').write('\n'.join(L))
    fc='';vs='';as_='';ins=[]
    for i,(s_,e_) in enumerate(iv):
        ins+=['-ss',f'{s_:.3f}','-t',f'{e_-s_:.3f}','-i',SRC,'-ss',f'{s_:.3f}','-t',f'{e_-s_:.3f}','-i',B+'aud.wav']
        fc+=f"[{1+2*i}:v]setpts=PTS-STARTPTS[v{i}];[{2+2*i}:a]asetpts=PTS-STARTPTS[a{i}];"
        vs+=f'[v{i}]';as_+=f'[a{i}]'
    fc+=f"{vs}concat=n={len(iv)}:v=1:a=0[cv];{as_}concat=n={len(iv)}:v=0:a=1[ca];"
    fc+="[cv]crop=184:138:887:343,scale=412:309:flags=lanczos,unsharp=3:3:0.6,eq=contrast=1.04:saturation=1.05[cam];"
    fc+=f"[0:v]null[bg];[bg][cam]overlay=1428:148:shortest=1,fade=t=in:st=0:d={fin},fade=t=out:st={T-fout:.3f}:d={fout}[vo];"
    fc+=f"[ca]afade=t=in:st=0:d=0.04,afade=t=out:st={T-0.04:.3f}:d=0.04[ao]"
    sh(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',lst,*ins,'-filter_complex',fc,'-map','[vo]','-map','[ao]','-t',f'{T:.3f}',
        '-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-r','30','-c:a','aac','-b:a','192k','-ar','48000',out])
    return T
