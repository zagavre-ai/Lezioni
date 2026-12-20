import sys,os
from montaggio import *
import scene_defs as SD
def vo(n):
    x,sp,ph=voice(n,V[n]);return x,sp,ph
cop_png(True);cop_png(False)
# render PNG slide (stati)
if not os.path.exists(W+'/sl/S5_2.png'):
    import runpy;runpy.run_path(os.path.dirname(os.path.abspath(__file__))+'/r_slides.py')
PH=[]
# 1 sigla
add('sigla',15,'d','clip',audio=[(0,rdwav(ROOT+'/scambio/mazzotti/sigle/Sigla_Psicologia_15s.mp4'),1.0)],path=ROOT+'/scambio/mazzotti/sigle/Sigla_Psicologia_15s.mp4',code='SG')
# 2 copertina con benvenuto (senza riquadro del docente)
x,sp,ph=vo('BENVENUTO');PH.append(ph);d=max(4.5,0.9+len(x)/SR+0.9 if len(x) else 4.5)
frames_piece('cop',dict(dur=d,els=SD.cop(False),page=''),[(0.9,x,1.0)],'w',10,code='CP')
# 3 introduzione del docente sulla copertina (riquadro solo qui)
doc('D0',code='D0')
# 4 presentazione degli argomenti (voce Kore, niente riquadro)
x,sp,ph=vo('ARGOMENTI');PH.append(ph);off=0.8;st=[(off+a,off+b) for a,b in sp];d=off+sp[-1][1]+1.2
frames_piece('argomenti',dict(dur=d,els=SD.argomenti(st),title=None,page=''),[(off,x,1.0)],'w',10,code='AG')
def ap_piece(k):
    x,sp,ph=vo('AP%d'%k);PH.append(ph);off=0.7;st=[(off+a,off+b) for a,b in sp]
    t,els=SD.ap(k,st);d=off+sp[-1][1]+1.2
    frames_piece('AP%d'%k,dict(dur=d,els=els,title=t,page=''),[(off,x,1.0)],'w',10,code='AP%d'%k)
def map_piece(n):
    x,sp,ph=vo('MAPPA%d'%n);PH.append(ph);off=0.7;st=[(off+a,off+b) for a,b in sp]
    assert len(st)==len(mappe.MAPS[n]['groups'])+1,(n,len(st))
    spec=mappe.spec(n,st,hold=4.0)
    last=st[-1][1]
    frames_piece('MAP%d'%n,spec,[(off,x,1.0),(last+0.2,snd('repaso'),0.8)],'w',10,code='MP%d'%n)
def pill(k):
    p=dark_pill(k);PH.append(False)
for k in range(4):
    dark_title(k);doc('D%d'%(k+1),code='D%d'%(k+1));ap_piece(k+1)
    if k==2:map_piece(1);map_piece(2)
    if k==3:map_piece(3)
    pill(k);dark_quiz(k)
# glossario
x,sp,ph=vo('GLOSSARIO');PH.append(ph);off=0.7;st=[(off+a,off+b) for a,b in sp];t,els=SD.glossario(st)
assert len(st)==11,len(st)
frames_piece('GL',dict(dur=off+sp[-1][1]+1.2,els=els,title=t,page=''),[(off,x,1.0)],'w',10,code='GL')
# ripasso finale (blu)
x,sp,ph=vo('RIPASSO_FINALE');PH.append(ph);off=1.0
spec=dict(type='final',kicker='Psicologia · La memoria',l1='RIEPILOGO',l2='FINALE',items=[[a,''] for a,_ in lez.ARG],sub='Ripassiamo insieme ciò che abbiamo imparato.',dur=round(off+sp[-1][1]+1.2,2))
frames_piece('RF',spec,[(0.1,snd('finale'),0.35),(off,x,1.0)],'d',15,code='RF',engine='dark')
# mappa finale della lezione: le tre mappe intere
x,sp,ph=vo('MAPPA_FINALE');PH.append(ph)
sg=[x[int(a*SR):int(b*SR)] for a,b in sp];sg=[fade(s,25) for s in sg]
# calcolo semplice: ogni mappa resta 4 s o quanto la frase; frase i parte alla comparsa della mappa i
tot=0;states=[];aud=[(0.4,sg[0],1.0)];t=0.0
for i in (1,2,3):
    n=max(4.0,len(sg[i])/SR+0.9+(len(sg[0])/SR+0.6 if i==1 else 0))
    pth=W+'/mapfull%d.png'%i
    if not os.path.exists(pth):
        with H.R() as r:
            k=len(mappe.MAPS[i]['groups'])+1;sp_=mappe.spec(i,[(0,1)]*k,hold=0.1,full=True);sp_['dur']=2;S.render_frames(r,sp_,W+'/mf',fps=1)
        Image.open(W+'/mf/00002.jpg').convert('RGB').save(pth,format='PNG')
    start=t if i>1 else len(sg[0])/SR+0.6+0.4
    aud.append((start,sg[i],1.0));states.append((pth,fr(n)));t+=n
add('MAPFIN',t,'w','states',audio=aud+[(0.0,snd('repaso'),0.0)],states=states,code='MF')
# verifica di sbarramento
dark_quiz(0,act='Verifica finale',topic='Verifica di sbarramento',pts="10 domande · per continuare almeno l'80%",code='Q5',dur=5.4,name='VER')
# sigla finale con avviso diritti, poi intro Compiti e compiti
add('sigfin',5,'d','clip',audio=[(0,rdwav(ROOT+'/kit/sigle/Sigla_finale_5s_con_avviso_diritti.mp4'),1.0)],path=ROOT+'/kit/sigle/Sigla_finale_5s_con_avviso_diritti.mp4',code='SF')
frames_piece('CI',dict(type='repaso',kicker='Per te',big='COMPITI',topic='Svolgi gli esercizi',tfs=84,caps=[],dur=3.5),[(0.2,snd('titolo'),1.0)],'d',15,code='CI',engine='dark')
x,sp,ph=vo('COMPITI');PH.append(ph);off=0.7;st=[(off+a,off+b) for a,b in sp]
assert len(st)==10,len(st)
stc=[None]+[(st[1+2*i][0],st[2+2*i][1]) for i in range(4)]+[st[9]]
t,els=SD.compiti(stc,voci.COMPITI)
frames_piece('CO',dict(dur=off+sp[-1][1]+1.5,els=els,title=t,page=''),[(off,x,1.0)],'w',10,code='CO')
