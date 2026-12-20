import os,sys,json,subprocess,hashlib
sys.path.insert(0,'/home/user/work/b')
import lib
from lib import *
from cards import C,SL,q
from trs import find
OUT='/home/user/work/pieces';os.makedirs(OUT,exist_ok=True);os.makedirs('/home/user/work/png',exist_ok=True)
# sotto-slide
GR={'p':[['p1','p2'],['p3','p4','p5'],['p6']],'d':[['d1','d2'],['d3','d4'],['d5']],'m':[['m1','m2'],['m3','m4'],['m5','m6']],'e':[['e1','e2','e3'],['e4','e5','e6']],'g':[['g1','g2'],['g3','g4']],'r':[['r1','r2'],['r3']]}
SUBS=[]  # (key, titolo, etichetta, [cardids], pagina)
CARD2SUB={}
for k,(tit,lab,ids) in SL.items():
    for grp in GR[k]:
        hh=sum(lib.card_h(lib.parse(C[i][0]),lib.CARD_W)[1] for i in grp)+18*(len(grp)-1)
        assert hh<=612,(grp,hh)
        sid=len(SUBS);SUBS.append([k,tit,lab,grp,sid+2])
        for i in grp: CARD2SUB[i]=sid
def png(sid,active):
    k,tit,lab,ids,pg=SUBS[sid]
    p='/home/user/work/png/s%02d_%s.png'%(sid,active if active is not None else 'n')
    if not os.path.exists(p):
        kws=[]
        for i in ids:
            for w in C[i][1]:
                if w not in kws: kws.append(w)
        lab2=lab
        im=slide(lab2,tit,[C[i][0] for i in ids],None if active is None else ids.index(active),pg,kws[:5])
        im.save(p)
    return p
if __name__=='__main__':
    for i,s in enumerate(SUBS): print(i,s[0],s[3],s[4])

from PIL import Image,ImageDraw
import numpy as np
SRC='/home/user/work/lez5.mp4'
A=np.load('/home/user/work/a.npy')
def lvl(t,w=0.05):
    s=A[int(t*16000):int((t+w)*16000)];return 20*np.log10(np.sqrt((s**2).mean())+1e-9) if len(s) else -99
def speech_start(t):  # primo istante >=t con voce
    while lvl(t)<-48: t+=0.02
    return t
def speech_end(t):    # ultimo istante di voce prima di t
    while lvl(t-0.05)<-48: t-=0.02
    return t
MASK='/home/user/work/png/mask.png'
if not os.path.exists(MASK):
    m=Image.new('L',(412*4,309*4),0);ImageDraw.Draw(m).rounded_rectangle((0,0,412*4-1,309*4-1),radius=14*4,fill=255)
    m.resize((412,309),Image.LANCZOS).save(MASK)
def build_piece(name,ts,te,spec,cam,first=None):
    """ts/te: inizio/fine voce (s sorgente). spec: [(t_src,cardid)] ordinato."""
    p0=ts-0.55;pe=te+0.45;D=round((pe-p0)*30)/30
    st=[]  # (t_rel, cardid)
    cur=spec[0][1] if first is None else first
    st.append((0.0,cur))
    for t,c in spec[1:] if first is None else spec:
        tr=max(0.05,t-0.15-p0)
        if tr>=D-0.2: continue
        if st and abs(tr-st[-1][0])<0.05: st[-1]=(st[-1][0],c)
        else: st.append((tr,c))
    # sequenza png con durate
    seq=[]
    for i,(t,c) in enumerate(st):
        t1=st[i+1][0] if i+1<len(st) else D
        p='/home/user/work/png/cover_cam.png' if c=='cover' else png(CARD2SUB[c],c)
        seq.append((p,t1-t))
    # accorpa
    lst='%s/%s.txt'%(OUT,name);acc=0.0;fr=0
    with open(lst,'w') as f:
        for i,(p,d) in enumerate(seq):
            acc+=d;n=round(acc*30)-fr;fr+=n
            if n<=0: continue
            f.write("file '%s'\nduration %.5f\n"%(p,n/30))
        f.write("file '%s'\n"%seq[-1][0])
    X,Y=cam
    fc=("[1:v]crop=184:138:%d:%d,scale=412:309:flags=lanczos,unsharp=5:5:0.7:5:5:0,eq=contrast=1.05:saturation=1.06,format=rgba[c];"
        "[2:v]format=gray[m];[c][m]alphamerge[cm];[0:v][cm]overlay=1428:148:format=auto,format=yuv420p[v]")%(X,Y)
    out='%s/%s.mp4'%(OUT,name)
    cmd=['ffmpeg','-v','error','-y','-r','30','-f','concat','-safe','0','-i',lst,'-ss','%.3f'%p0,'-t','%.3f'%D,'-i',SRC,
         '-loop','1','-framerate','30','-i',MASK,'-filter_complex',fc,'-map','[v]','-frames:v',str(round(D*30)),'-r','30',
         '-c:v','libx264','-preset','veryfast','-crf','14','-an',out]
    subprocess.run(cmd,check=True)
    return dict(name=name,video=out,p0=p0,dur=D,states=st)
CAM1=(686,423);CAM2=(841,338)
