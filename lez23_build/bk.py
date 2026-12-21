import json, os, subprocess, sys, math, re
from multiprocessing import Pool
from lib import *
import content as C, slides
bt_np=26
YEARS={'millenovecentocinquantaquattro':'1954','millenovecentocinquantacinque':'1955','millenovecentocinquantotto':'1958','millenovecentoquarantotto':'1948','millenovecentoquarantanove':'1949','millenovecentosessantuno':'1961','ottanta per cento':'80%'}
def disp(s):
    for k,v in YEARS.items(): s=s.replace(k,v)
    return s
def hasvox(n): return os.path.exists(f'vn/{n}.wav')
def vdur(n,est): return dur(f'vn/{n}.wav') if hasvox(n) else est
TIT=[(["Le ricerche classiche","e Banfield"],"Montegrano · familismo amorale"),(["Becker e i musicisti","da ballo"],"Osservazione partecipante · devianza"),
     (["Rosenthal e Jacobson"],"Profezia che si autoadempie · effetto Pigmalione"),(["Interdisciplinarità","e proposte di ricerca"],"Genere · ricerca personale")]
BIG=["BANFIELD","BECKER","ROSENTHAL E JACOBSON","INTERDISCIPLINARITÀ"]
jobs=[]   # kind: card (schede) | white (png states)
def J(**k): jobs.append(k)
for i in range(4):
    k=i+1
    J(name=f'TIT{k}',kind='card',spec=dict(type='title',num=f'{k:02d}',total=4,lines=TIT[i][0],ex=TIT[i][1],fs=110,lineY=720,dur=3.0),dur=3.0,jingle=('titolo',0.0))
    cu=cues(f'A{k}_APPROF'); L=0.8; d=fr(L+vdur(f'A{k}_APPROF',50)+1.0)
    J(name=f'APP{k}',kind='card',spec=dict(type='one',kicker='Approfondimento',big=BIG[i],bfs=100 if i!=2 else 80,topic=C.ARG_BREVE[i],
        caps=[[a+L,b+L,disp(x)] for a,b,x in cu],dur=d),dur=d,voice=(f'A{k}_APPROF',L))
    cu=cues(f'A{k}_RIPASSO')[1:]; L=3.4; d=fr(L+vdur(f'A{k}_RIPASSO',28)+1.0)
    J(name=f'PIL{k}',kind='card',spec=dict(type='lines',kicker='Pillola di ripasso',big='RIPASSO',topic=C.ARG_BREVE[i],items=[disp(x) for a,b,x in cu],
        times=[a+L for a,b,x in cu],dur=d),dur=d,voice=(f'A{k}_RIPASSO',L),jingle=('repaso',0.0))
    J(name=f'QUIZ{k}',kind='card',spec=dict(type='quiz',act=f'Quiz {k}',tfs=64,topic=C.ARG_BREVE[i],pts="5 domande · per continuare almeno l'80%",dur=4.9),dur=4.9,jingle=('quiz',0.5))
cu=cues('GLOSSARIO'); L=0.8; d=fr(L+vdur('GLOSSARIO',60)+1.0)
J(name='GLOSS',kind='card',spec=dict(type='one',kicker='Glossario',big='GLOSSARIO',bfs=120,topic='I termini della lezione',cfs=46,
   caps=[[a+L,b+L,re.sub(r'^([^:]+):',r'<b style="color:#E3A95C">\1</b>:',disp(x),1)] for a,b,x in cu[1:]],dur=d),dur=d,voice=('GLOSSARIO',L))
cu=cues('RIPASSO_FINALE'); d=fr(0.8+vdur('RIPASSO_FINALE',30)+1.0)
J(name='RIPFIN',kind='card',spec=dict(type='final',kicker='Scienze umane',l1='RIPASSO',l2='FINALE',items=[[x,''] for x in C.ARG_BREVE],sub='Ripassiamo insieme ciò che abbiamo imparato.',dur=d),dur=d,voice=('RIPASSO_FINALE',0.8))
vv=vdur('VERIFICA',5.0); d=fr(3.9+vv+0.8)
J(name='VERIF',kind='card',spec=dict(type='quiz',act='Verifica',tfs=64,topic='Verifica finale',kick='Pausa del video · Verifica',pts="10 domande · per continuare almeno l'80%",dur=d),dur=d,voice=('VERIFICA',3.9),jingle=('quiz',0.5))
J(name='COMPINTRO',kind='card',spec=dict(type='plain',kicker='Scienze umane · Ricerche classiche',big='COMPITI',bfs=230,topic='Da svolgere e consegnare',dur=3.5),dur=3.5,jingle=('titolo',0.0))
# schermate bianche con voce
vb=vdur('BENVENUTO',6.5); J(name='COVER',kind='white',states=[(0,'cover_nocam')],dur=fr(0.8+vb+1.0),voice=('BENVENUTO',0.8))
cu=cues('ARGOMENTI'); st=[(0,'arg_0')]
for j,(a,b,x) in enumerate(cu[1:]): st.append((fr(a+0.8),f'arg_{j+1}'))
J(name='ARGS',kind='white',states=st,dur=fr(0.8+vdur('ARGOMENTI',20)+1.0),voice=('ARGOMENTI',0.8))
cu=cues('COMPITI'); st=[(0,None)]; comp=[]
for j,(a,b,x) in enumerate(cu): pass
# compiti: frasi "Primo compito." ecc. e la chiusura "Svolgi"
tx=TV['COMPITI']; parts=re.split(r'(?:Primo|Secondo|Terzo|Quarto) compito\. ',tx)[1:]
close=parts[3].split('Svolgi',1); parts[3]=close[0].strip(); closing='Svolgi'+close[1]
parts=[p.strip() for p in parts]
starts=[a for a,b,x in cu if re.match(r'(Primo|Secondo|Terzo|Quarto) compito\.',x)]
tclose=[a for a,b,x in cu if x.startswith('Svolgi')][0]
L=0.8
compspec=[]
for j in range(4):
    compspec.append(dict(kick='Compiti',title=f'Compito {j+1}',tfs=64,cards=[('',parts[j])],active=0,cam=False,foot=C.MATERIA,page=bt_np+j))
compspec.append(dict(kick='Compiti',title='Consegna',tfs=64,cards=[('',closing)],active=0,cam=False,foot=C.MATERIA,page=bt_np+4))
J(name='COMPITI',kind='white',states=[(0,'comp_0')]+[(fr(starts[j]+L),f'comp_{j}') for j in range(1,4)]+[(fr(tclose+L),'comp_4')],dur=fr(L+vdur('COMPITI',81)+1.5),voice=('COMPITI',L),compspec=compspec)
json.dump(jobs,open('jobs.json','w'),ensure_ascii=False,indent=0)
def do(j):
    if j['kind']!='card': return
    out=f"sc/{j['name']}"
    if os.path.exists(out+'.mp4'): return
    import schede_spagnolo as S
    S.render(j['spec'],out,0.5)
if __name__=='__main__':
    if sys.argv[1]=='render':
        with Pool(3) as p: p.map(do,jobs,chunksize=1)
    print(len(jobs),'lavori',[ (j['name'],j['dur']) for j in jobs])
