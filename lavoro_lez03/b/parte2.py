import sys,os,json
sys.path.insert(0,'/home/user/work/b')
import parte1 as p
from parte1 import *
p.PI=W+'p2/'; p.PC=p.PI+'pezzi/'; os.makedirs(p.PC,exist_ok=True)
PI=p.PI; PC=p.PC
def imgpath(n):
    f=f'/home/user/work/img_t/IMG_T{n}.png'
    return 'file://'+(f if os.path.exists(f) else '/home/user/work/img_t/IMG_T13.png')   # segnaposto: sostituire
def parte2():
    L=[]
    L.append(('SIG',KIT_S+'Sigla_Laboratori_moda_15s.mp4',True))
    L.append(('SPI0',p.scena('SPI0',{'mode':'title','dark':True,'title':'Ripasso della Parte precedente'},['INTRO_SPIEGONE'],lead=0.8,coda=0.6,suoni=[(KIT+'titolo.wav',0.3)]),False))
    for t in T[:6]:
        n=t['n']; img={1:'Figurino_gonna_tubo_acquerello'}.get(n,f'IMG_T{n}')
        L.append((f'SPI{n}',p.scena(f'SPI{n}',{'mode':'approf','dark':False,'title':t['titolo'],'img':f'file:///home/user/work/img_t/{img}.png','chips':[t['rip'][0]]},[f'RIP_{n}'],lead=0.8,coda=1.0),False))
    for t in T[6:]:
        n=t['n']
        L.append((f'TIT{n}',p.scena(f'TIT{n}',{'mode':'title','dark':True,'title':t['titolo']},[],fixed=4.0,suoni=[(KIT+'titolo.wav',0.3)]),False))
        L.append((f'PROF{n}',W+f'o/prof_T{n}.mp4',False))
        L.append((f'AN{n}',p.scena(f'AN{n}',{'mode':'approf','dark':False,'title':t['titolo'],'img':imgpath(n),'chips':t['an_chip']},[f'AN_{n}'],lead=1.0,coda=1.5),False))
        L.append((f'PIL{n}',p.scena(f'PIL{n}',{'mode':'rows','dark':True,'kicker':'RIPASSO','title':t['titolo'],'rows':[x[0] for x in t['p']],'top':280,'h':150},[f'P_{n}_{i}' for i in range(1,5)],lead=1.0,coda=1.5,suoni=[(KIT+'repaso.wav',0.2)]),False))
        L.append((f'QUIZ{n}',p.scena(f'QUIZ{n}',{'mode':'quiz','dark':True,'title':t['titolo']},[],fixed=4.5,suoni=[(KIT+'quiz.wav',0.5)]),False))
    L.append(('GLO0',p.scena('GLO0',{'mode':'title','dark':True,'title':'Glossario'},['INTRO_GLOSSARIO'],lead=0.8,coda=0.6,suoni=[(KIT+'titolo.wav',0.3)]),False))
    L.append(('GLO2',p.scena('GLO2',{'mode':'rows','dark':True,'kicker':'GLOSSARIO','title':'Le parole importanti','rows':[f'<span><b style="color:#FFE600">{a}</b> — {s}</span>' for a,v,s in GLOS2],'top':250,'fs':32,'gap':14},[f'GLO2_{k}' for k in range(1,7)],lead=1.0,coda=1.5),False))
    L.append(('RIP0',p.scena('RIP0',{'mode':'title','dark':True,'title':'Ripasso finale'},['INTRO_RIPASSO'],lead=0.8,coda=0.6,suoni=[(KIT+'titolo.wav',0.3)]),False))
    L.append(('RIPA',p.scena('RIPA',{'mode':'rows','dark':True,'kicker':'RIPASSO FINALE','title':'Argomento per argomento','rows':[t['rip'][0] for t in T[:8]],'top':220,'fs':30,'gap':10},[f'RIP_{n}' for n in range(1,9)],lead=1.0,coda=1.2),False))
    L.append(('RIPB',p.scena('RIPB',{'mode':'rows','dark':True,'kicker':'RIPASSO FINALE','title':'Argomento per argomento','rows':[t['rip'][0] for t in T[8:]],'top':220,'fs':30,'gap':10},[f'RIP_{n}' for n in range(9,16)],lead=1.0,coda=1.2),False))
    L.append(('VERIFICA',p.scena('VERIFICA',{'mode':'quiz','dark':True,'title':'Verifica finale'},['VERIFICA'],lead=1.0,coda=1.0,suoni=[(KIT+'quiz.wav',0.5)]),False))
    L.append(('FIN',KIT_S+'Sigla_finale_5s_con_avviso_diritti.mp4',False))
    out=[]
    for nome,f,first in L:
        if first or nome=='FIN': out.append(f); continue
        if not os.path.exists(f) or (nome.startswith('PROF') and not any(l.startswith(nome[4:]+' ') for l in open(W+'o/p2.log'))):
            print('manca',f); out.append(None); continue
        out.append(finish(f,PC+nome+'.mp4'))
    if None in out: return out
    open(PI+'lista.txt','w').write(''.join(f"file '{f}'\n" for f in out))
    return out
if __name__=='__main__':
    o=parte2(); print(len(o),'pezzi')
