import sys,json
sys.path.insert(0,'/home/user/w/b')
import scenes,mappe
from scenes import *
# mappe: solo audio
for a,v in [('A1','A1_MAPPA'),('A2','A2_MAPPA'),('A3','A3_MAPPA'),('A5','A5_MAPPA'),('FIN','MAPPA_FINALE')]:
    j=json.load(open(OUT+f'MAP_{a}.json')); end=j['fine_voce']
    au=vox_ev(v,0.9)+[(J('repaso'),end+0.2,-10)]
    mix(au,j['dur'],OUT+f'MAP_{a}.wav'); print(a,end,j['dur'])
# verifica 11/15/19 s
for k in range(1,11):
    j=json.load(open(OUT+f'VER_{k:02d}.json')); dur=j['dur']
    au=[(J('quiz'),0.5,-4)]; t=3.5; i=0
    while t<dur-3.5: au.append((J('repaso' if i%2==0 else 'titolo'),t,-10)); t+=3.0; i+=1
    au.append((J('trans'),dur-3.0,-8))
    mix(au,dur,OUT+f'VER_{k:02d}.wav')
