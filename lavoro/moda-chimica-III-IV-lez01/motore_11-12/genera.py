import sys,json; sys.path.insert(0,'/tmp/w/build')
from lezione import *
from sottotitoli import vtt
from finale import info
tl=json.load(open(W+'/timeline_Parte1.json')); st={n:a for n,a,b in tl}
kore=[]
def add(piece,voice,off,key=None):
    w=vox(voice); caps=V[key or voice]; T=frasi_wav(w,len(caps)) or stima(caps,0.5)
    for (a,b),tx in zip(T,caps): kore.append((st[piece]+off+a,st[piece]+off+b,tx))
for i in range(1,8): add(f'AN{i}',f'AN{i}',0)
for i,m in enumerate(['M1','M2','M3','M4'],1): add(m,f'MAP{i}',0)
add('MF','MF',0)
for i in range(1,6):
    r=vox(f'R{i}'); add(f'P{i}',f'R{i}',1.0)
    add(f'P{i}',f'S{i}',durata(r)+1.4)
add('COP','INTRO2',0.6); add('GL','GL1',0.6); add('RF','RF1',1.2); add('FIN','FIN1',0.8); add('CO','COMPITI',1.0)
n=vtt(tl,info,kore,W+'/Chimica_Lez1_Parte1.vtt'); print('cue',n)
