import sys; sys.path.insert(0,'/tmp/w/build')
from lezione import *
for n in ['AN7','AN6','AN5','AN4']:
    if not done(f'{W}/v/{n}.mp4'): fai_an(n)
for m,v in [('M4','MAP4'),('M3','MAP3')]: mappa(m,v,f'{W}/v/{m}.mp4')
glossario(); riepilogo(); mappa_fin(); verifica(); fine(); compiti_intro()
print('B ok')
