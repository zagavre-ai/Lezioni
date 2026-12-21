import sys, os, json
from kore import *
import prof
from multiprocessing import Pool
T4=ARGOMENTI
COMP=json.load(open('/home/user/w/build/compiti_testi.json'))
def sig_clip(name,src,dur):
    N=int(round(dur*FPS))
    run(['ffmpeg','-v','error','-y','-i',src,'-vf','fps=30,scale=1920:1080,format=yuv420p','-frames:v',str(N),'-an','-c:v','libx264','-preset','veryfast','-crf','19','-g','60','-bf','2',OUT+f'/{name}.mp4'])
    x=load_audio(src); n=int(dur*48000); x=x[:n]
    if len(x)<n: x=np.pad(x,((0,n-len(x)),(0,0)))
    save_wav(OUT+f'/{name}.wav',x); return dict(name=name,dur=dur,frames=N,real=True)
def specs():
    S=[]
    S.append(('SIG','sig',dict(src='/home/user/w/Sigla_SU.mp4',dur=15.0)))
    S.append(('COV','kore',dict(name='COV',kind='dark',scene=lambda t,B: cover(t),voice='A0_BENVENUTO',lead=1.7,tail=0.8,tail_trans=True)))
    S.append(('D0','prof',{}))
    S.append(('ARG','kore',dict(name='ARG',kind='dark',scene=lambda t,B: argomenti(B)(t),voice='A0_ARGOMENTI',lead=1.7,tail=1.2)))
    def tcard(k): 
        sc=title_card(k,T4[k-1]); return ('T%d'%k,'kore',dict(name='T%d'%k,kind='dark',scene=sc,dur=6.4,head='trans',jingles=[('titolo',2.0,1.0)],tail_trans=True))
    def ap(n,voice,sc,nxt_prof=False): return (n,'kore',dict(name=n,kind='dark',scene=(lambda t,B,sc=sc: sc(t,B)),voice=voice,lead=1.7,tail=1.0,tail_trans=nxt_prof))
    def pil(k):
        sc=lines_scene("Ripasso",T4[k-1],PILLOLE[k]); return ('PIL%d'%k,'kore',dict(name='PIL%d'%k,kind='dark',scene=(lambda t,B,sc=sc: sc(t,B)),voice='P%d_PILLOLA'%k,lead=3.4,tail=1.5,head='repaso'))
    def q(k):
        return ('Q%d'%k,'kore',dict(name='Q%d'%k,kind='dark',scene=quiz_card(k,T4[k-1]),dur=4.3,head=None,jingles=[('quiz',0.5,1.0)]))
    S.append(tcard(1)); S.append(('D1','prof',{})); S.append(ap('AP1','A1_APPROF',approf1())); S.append(pil(1)); S.append(q(1))
    S.append(tcard(2)); S.append(('D2','prof',{})); S.append(ap('AP2','A2_APPROF',approf2())); S.append(pil(2)); S.append(q(2))
    S.append(tcard(3)); S.append(('D3a','prof',{})); S.append(ap('AP3a','A3_APPROF1',approf3a(),True)); S.append(('D3b','prof',{})); S.append(ap('AP3b','A3_APPROF2',approf3b())); S.append(pil(3)); S.append(q(3))
    S.append(tcard(4)); S.append(('D4','prof',{})); S.append(ap('AP4','A4_APPROF',approf4())); S.append(pil(4)); S.append(q(4))
    ms=mappa_scene()
    S.append(('MAP','kore',dict(name='MAP',kind='white',scene=(lambda t,B: ms(t,B)),voice='M_MAPPA',lead=1.2,tail=4.0,tail_trans=True)))
    S.append(('GLO','kore',dict(name='GLO',kind='dark',scene=(lambda t,B,sc=glossario(): sc(t,B)),voice='G_GLOSSARIO',lead=1.7,tail=1.2)))
    S.append(('RIP','kore',dict(name='RIP',kind='dark',scene=(lambda t,B,sc=ripasso_finale(): sc(t,B)),voice='R_RIPASSO',lead=1.7,tail=1.2)))
    S.append(('VER','kore',dict(name='VER',kind='dark',scene=verifica_card(),dur=4.4,head=None,jingles=[('quiz',0.5,1.0),('trans',2.3,0.55)])))
    S.append(('FINE','kore',dict(name='FINE',kind='dark',scene=fine_card(),dur=5.3,head=None,jingles=[('finale',0.0,1.0)])))
    S.append(('SIGF','sig',dict(src='/home/user/Lezioni/kit/sigle/Sigla_finale_5s_con_avviso_diritti.mp4',dur=5.0)))
    S.append(('CI','kore',dict(name='CI',kind='dark',scene=compiti_intro(),dur=3.6,head=None,jingles=[('titolo',0.2,1.0),('trans',1.6,0.55)])))
    S.append(('COMP','kore',dict(name='COMP',kind='dark',scene=(lambda t,B,sc=compiti_scene(COMP): sc(t,B)),voice='C_COMPITI',lead=0.8,tail=1.5,head=None)))
    return S
SPECS=None
def work(i):
    n,kind,sp=SPECS[i]
    if os.path.exists(OUT+f'/{n}.ok') and not os.environ.get('FORCE'): return json.load(open(OUT+f'/{n}.ok'))
    if kind=='sig': r=sig_clip(n,sp['src'],sp['dur'])
    elif kind=='kore': r=kore_clip(sp)
    else: return None
    json.dump(r,open(OUT+f'/{n}.ok','w')); return r
if __name__=='__main__':
    names=sys.argv[1:]
    SPECS=specs()
    todo=[i for i,s in enumerate(SPECS) if (not names or s[0] in names) and s[1]!='prof']
    with Pool(2) as p:
        for r in p.imap_unordered(work,todo): print(r,flush=True)
