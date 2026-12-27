# lez.py PARTE  (1|2|3)  -> /home/user/work/pN/lista.txt   (VOX_FINALE=1 per il render definitivo con voci reali)
import sys,os,json,re,importlib,glob
sys.path.insert(0,'/home/user/work/b'); sys.path.insert(0,'/home/user/work/figs')
import parte1 as p
from parte1 import *
PART=int(sys.argv[1]) if len(sys.argv)>1 else 1
CFG={1:dict(top=range(1,7),dir='p1'),2:dict(top=range(7,12),dir='p2'),3:dict(top=range(12,16),dir='p3')}[PART]
p.PI=W+CFG['dir']+'/'; p.PC=p.PI+'pezzi/'; os.makedirs(p.PC,exist_ok=True); PI=p.PI; PC=p.PC
FIGS={}
for f in glob.glob('/home/user/work/figs/fig_t*.py'):
    n=int(re.findall(r'\d+',os.path.basename(f))[0]); m=importlib.import_module(os.path.basename(f)[:-3])
    FIGS[n]=m.FIGS
ORD1=['T1_dietro','T1_davanti','T1_sagoma_dietro','T1_sagoma_davanti','T1_cintura','T1_mappa_vv2','T1_sagoma_vv2','T1_strisce']
def figs(n):
    L=FIGS[n]
    if n==1: L=sorted(L,key=lambda F:ORD1.index(F['slug']))
    return L
def imgp(n):
    if n==1: return 'file:///home/user/work/img_t/Figurino_gonna_tubo_acquerello.png'
    f=f'/home/user/work/img_t/IMG_T{n}.png'
    return 'file://'+(f if os.path.exists(f) else '/home/user/work/img_t/IMG_T13.png')   # segnaposto per 14 e 15
def topic(L,n):
    t=[x for x in T if x['n']==n][0]
    L.append((f'TIT{n}',p.scena(f'TIT{n}',{'mode':'title','dark':True,'title':t['titolo']},[],fixed=4.0,suoni=[(KIT+'titolo.wav',0.3)]),False))
    L.append((f'PROF{n}',W+f'o/prof_T{n}.mp4',False))
    for F in figs(n):
        st,fr,say=F['build'](); TESTI[F['voice']]=say
        L.append((f"F_{F['slug']}",p.scena(f"F_{F['slug']}",{'mode':'fig','dark':False,'title':F['title'],'steps':st,'frac':fr},[F['voice']],lead=1.0,coda=1.5),False))
    L.append((f'AN{n}',p.scena(f'AN{n}',{'mode':'approf','dark':False,'title':t['titolo'],'img':imgp(n),'chips':t['an_chip']},[f'AN_{n}'],lead=1.0,coda=1.5),False))
    L.append((f'PIL{n}',p.scena(f'PIL{n}',{'mode':'rows','dark':True,'kicker':'RIPASSO','title':t['titolo'],'rows':[x[0] for x in t['p']],'top':280,'h':150},[f'P_{n}_{i}' for i in range(1,5)],lead=1.0,coda=1.5,suoni=[(KIT+'repaso.wav',0.2)]),False))
    L.append((f'QUIZ{n}',p.scena(f'QUIZ{n}',{'mode':'quiz','dark':True,'title':t['titolo']},[],fixed=4.5,suoni=[(KIT+'quiz.wav',0.5)]),False))
def spiegone(L,tops,tag):
    L.append(('SPI0',p.scena(f'SPI0_{tag}',{'mode':'title','dark':True,'title':'Ripasso della Parte precedente'},['INTRO_SPIEGONE'],lead=0.8,coda=0.6,suoni=[(KIT+'titolo.wav',0.3)]),False))
    for n in tops:
        t=[x for x in T if x['n']==n][0]
        L.append((f'SPI{n}',p.scena(f'SPI{n}',{'mode':'approf','dark':False,'title':t['titolo'],'img':imgp(n),'chips':[t['rip'][0]]},[f'RIP_{n}'],lead=0.8,coda=1.0),False))
def chiusura(L,gl,gname,rip,final):
    L.append((gname+'0',p.scena(gname+'0',{'mode':'title','dark':True,'title':'Glossario'},['INTRO_GLOSSARIO'],lead=0.8,coda=0.6,suoni=[(KIT+'titolo.wav',0.3)]),False)) if PART>1 else None
    G=GLOS1 if PART==1 else GLOS2; sel=gl
    L.append((gname,p.scena(gname,{'mode':'rows','dark':True,'kicker':'GLOSSARIO','title':'Le parole importanti','rows':[f'<span><b style="color:#FFE600">{G[k-1][0]}</b> — {G[k-1][2]}</span>' for k in sel],'top':250,'fs':32,'gap':14},[f"GLO{1 if PART==1 else 2}_{k}" for k in sel],lead=1.0,coda=1.5),False))
    if PART>1: L.append(('RIP0',p.scena(f'RIP0_{PART}',{'mode':'title','dark':True,'title':'Ripasso finale'},['INTRO_RIPASSO'],lead=0.8,coda=0.6,suoni=[(KIT+'titolo.wav',0.3)]),False))
    L.append(('RIP',p.scena(f'RIP_{PART}',{'mode':'rows','dark':True,'kicker':'RIPASSO FINALE','title':'Argomento per argomento','rows':[[t for t in T if t['n']==n][0]['rip'][0] for n in rip],'top':250 if len(rip)<=6 else 220,'fs':34 if len(rip)<=6 else 30,'gap':14 if len(rip)<=6 else 10},[f'RIP_{n}' for n in rip],lead=1.0,coda=1.5),False))
def build():
    L=[('SIG',KIT_S+'Sigla_Laboratori_moda_15s.mp4',True)]
    tops=list(CFG['top'])
    if PART==1:
        items=[t['titolo'] for t in T[:6]]
        L.append(('COV',p.scena('COV',{'mode':'cover','dark':True,'title':TITOLO,'img':'file:///home/user/work/img_t/Figurino_gonna_tubo_acquerello.png','items':items},['COV_BENVENUTO'],lead=1.0),False))
    elif PART==2: spiegone(L,range(1,7),'P2')
    else: spiegone(L,range(7,12),'P3')
    for n in tops: topic(L,n)
    if PART==1: chiusura(L,[1,2,3,4,5,6],'GLO1',range(1,7),False)
    elif PART==2: chiusura(L,[1,2,3,4],'GLO2a',range(7,12),False)
    else:
        chiusura(L,[5,6],'GLO2b',range(12,16),False)
        L.append(('VERIFICA',p.scena('VERIFICA',{'mode':'quiz','dark':True,'title':'Verifica finale'},['VERIFICA'],lead=1.0,coda=1.0,suoni=[(KIT+'quiz.wav',0.5)]),False))
    L.append(('FIN',KIT_S+'Sigla_finale_5s_con_avviso_diritti.mp4',False))
    out=[]
    for nome,f,first in L:
        if first or nome=='FIN': out.append(f); continue
        if not os.path.exists(f): print('manca',f); out.append(None); continue
        out.append(finish(f,PC+nome+'.mp4'))
    if None in out: return out
    open(PI+'lista.txt','w').write(''.join(f"file '{f}'\n" for f in out)); return out
if __name__=='__main__':
    o=build(); print(len(o),'pezzi')
