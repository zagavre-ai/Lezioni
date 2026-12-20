import sys,os; sys.path.insert(0,'/home/user/lav/build'); sys.path.insert(0,'/home/user/lav/scambio/strumenti'); sys.path.insert(0,'/home/user/lav/scambio/strumenti/letteratura_spagnolo')
from core import *
import voci, lez, ui, prof
from prof import PAGE
import render_fast
SU=K+'/suoni/'
CHIP=["Raccolta · Caccia · Pesca","Domesticazione · Transumanza","Mezzaluna fertile · Sedentarietà","Quattro fasi · Sostenibilità"]
def righe(t):
    if len(t)<=16: return [t],150,600
    w=t.split(); best=None
    for i in range(1,len(w)):
        a,b=' '.join(w[:i]),' '.join(w[i:]); m=max(len(a),len(b))
        if best is None or m<best[0]: best=(m,[a,b])
    m=best[0]; return best[1],(128 if m<=17 else (108 if m<=21 else 92)),720
def blue(name,spec,fps):
    out=f'{TMP}/{name}.mp4'
    if not os.path.exists(out): render_fast.render_many([(spec,out,fps)])
    return out
def titolo(n):
    l,fs,ly=righe(lez.ARG[n-1]); sp=dict(type='title',num=f'{n:02d}',total=4,lines=l,ex=CHIP[n-1],fs=fs,lineY=ly,dur=3.6)
    v=blue(f'T{n}',sp,30); wav=f'{TMP}/T{n}.wav'; audio_mix([(0,SU+'titolo.wav',0)],3.6,wav,fade=0.0)
    return enc(f'T{n}',['-i',v],'[0:v]null[v]','v',3.6,wav,fadecol='#0B1530')
def ripasso(n):
    nm=f'A{n}_RIP'; text=voci.V[nm]; st,d=sent_times(nm,text); p,_=voice(nm); V0=2.6
    total=V0+d+1.5; ss=sentences(text)
    caps=[[round(V0+st[i],2),round(V0+(st[i+1] if i+1<len(st) else d),2),s] for i,s in enumerate(ss)]
    tit=lez.ARG[n-1]; sp=dict(type='repaso',kicker='Pillola di scienze umane',big='RIPASSO',topic=tit,tfs=(84 if len(tit)<=30 else max(52,int(84*30/len(tit)))),caps=caps,dur=total)
    v=blue(f'R{n}',sp,15); wav=f'{TMP}/R{n}.wav'; audio_mix([(0,SU+'repaso.wav',0),(V0,p,0)],total,wav,fade=0.03)
    return enc(f'RP{n}',['-i',v],'[0:v]null[v]','v',total,wav,fadecol='#0B1530')
def quiz(n):
    tit=lez.ARG[n-1]; sp=dict(type='quiz',topic=tit,tfs=(84 if len(tit)<=22 else max(54,int(84*22/len(tit)))),act=f'Quiz {n}',pts="5 domande · per continuare almeno l'80%",dur=4.6)
    v=blue(f'Q{n}',sp,30); wav=f'{TMP}/Q{n}.wav'; audio_mix([(0.5,SU+'quiz.wav',0)],4.6,wav,fade=0.0)
    return enc(f'Q{n}',['-i',v],'[0:v]null[v]','v',4.6,wav,fadecol='#0B1530')
def verifica():
    sp=dict(type='quiz',topic='Strategie di adattamento',tfs=64,act='Verifica',pts="10 domande · per continuare almeno l'80%",dur=4.6)
    v=blue('VER',sp,30); wav=f'{TMP}/VER.wav'; audio_mix([(0.5,SU+'quiz.wav',0)],4.6,wav,fade=0.0)
    return enc('VER',['-i',v],'[0:v]null[v]','v',4.6,wav,fadecol='#0B1530')
def riepilogo():
    p,d=voice('RIEP'); total=1.0+d+1.7
    sp=dict(type='final',kicker='Scienze umane',l1='RIEPILOGO',l2='FINALE',items=[[a,''] for a in lez.ARG],sub='Ripassiamo insieme ciò che abbiamo imparato.',dur=total)
    v=blue('RF',sp,15); wav=f'{TMP}/RF.wav'; audio_mix([(0,SU+'trans.wav',-6),(1.0,p,0)],total,wav)
    return enc('RF',['-i',v],'[0:v]null[v]','v',total,wav,fadecol='#0B1530')
def sigla():
    wav=f'{TMP}/sigla.wav'; sh(['ffmpeg','-y','-v','error','-i',K+'/sigle/Sigla_Storia_15s.mp4','-vn','-ar','48000','-ac','2','-t','15',wav])
    sh(['ffmpeg','-y','-v','error','-f','lavfi','-i','color=c=black:s=1920x1080:r=30:d=15','-vf',"drawtext=fontfile=/root/.fonts/BricolageGrotesque-ExtraBold.ttf:text='SCIENZE UMANE':fontcolor=white:fontsize=120:x=(w-tw)/2:y=(h-th)/2,drawtext=fontfile=/root/.fonts/Figtree-Bold.ttf:text='segnaposto sigla':fontcolor=0x888888:fontsize=30:x=(w-tw)/2:y=700",'-c:v','libx264','-crf','18',f'{TMP}/sigla_v.mp4'])
    return enc('SIGLA',['-i',f'{TMP}/sigla_v.mp4'],'[0:v]null[v]','v',15.0,wav,fadecol='black',first=True)
def sigla_finale():
    f=K+'/sigle/Sigla_finale_5s_con_avviso_diritti.mp4'; wav=f'{TMP}/sf.wav'; sh(['ffmpeg','-y','-v','error','-i',f,'-vn','-ar','48000','-ac','2','-t','5',wav])
    return enc('SIGFIN',['-i',f],'[0:v]scale=1920:1080,fps=30[v]','v',5.0,wav,fadecol='black',last=True)
def cover_welcome():
    p,d=voice('BENVENUTO'); total=0.8+d+1.0
    with ui.R() as r: r.cover(False,f'{TMP}/cover0.png',lez.TITOLO,lez.ARG)
    wav=f'{TMP}/cv0.wav'; audio_mix([(0,SU+'trans.wav',-6),(0.8,p,0)],total,wav)
    return enc('CV0',['-loop','1','-framerate','30','-t',f'{total:.3f}','-i',f'{TMP}/cover0.png'],'[0:v]null[v]','v',total,wav)
def cover_prof():
    a,b=lez.BLK[0]; N=int(round((b-a)*30)); d=N/30
    with ui.R() as r: r.cover(True,f'{TMP}/cover1.png',lez.TITOLO,lez.ARG)
    wav=f'{TMP}/prof0.wav'; prof.prof_audio(a,b,wav)
    fc=("[0:v]format=rgba[base];[1:v]crop=180:135:859:342,scale=412:309:flags=lanczos,eq=contrast=1.06:saturation=1.08:brightness=0.01,unsharp=5:5:0.9:3:3:0.0,format=rgba[c0];"
        "[2:v]format=gray[m];[c0][m]alphamerge[cam];[base][cam]overlay=1428:148:shortest=1,trim=end_frame=%d,setpts=PTS-STARTPTS[v]"%N)
    inp=['-loop','1','-framerate','30','-t',f'{d:.3f}','-i',f'{TMP}/cover1.png','-ss',f'{a:.3f}','-t',f'{d:.3f}','-i',SRC,'-loop','1','-framerate','30','-t',f'{d:.3f}','-i',prof.mask()]
    return enc('P0',inp,fc,'v',d,wav)
if __name__=='__main__':
    for a in sys.argv[1:]: print(eval(a))
