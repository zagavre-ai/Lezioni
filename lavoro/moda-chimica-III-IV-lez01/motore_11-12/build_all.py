import sys; sys.path.insert(0,'/tmp/w/build')
from lezione import *
for i in range(1,6): titolo_card(i); pillola(i); quiz_card(i)
for n in ['AN1','AN2','AN3','AN4','AN5','AN6','AN7']:
    if not done(f'{W}/v/{n}.mp4'): fai_an(n)
for m,v in [('M1','MAP1'),('M2','MAP2'),('M3','MAP3'),('M4','MAP4')]: mappa(m,v,f'{W}/v/{m}.mp4')
copertina(); glossario(); riepilogo(); mappa_fin(); verifica(); fine(); compiti_intro(); compiti()
print('MANCANTI',sorted(MANC))
