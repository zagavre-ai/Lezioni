import sys; sys.path.insert(0,'/tmp/w/build')
from lezione import *
for i in [5,4,3]: titolo_card(i); quiz_card(i); pillola(i)
for n in ['AN3','AN2']:
    if not done(f'{W}/v/{n}.mp4'): fai_an(n)
mappa('M2','MAP2',f'{W}/v/M2.mp4')
print('C ok')
