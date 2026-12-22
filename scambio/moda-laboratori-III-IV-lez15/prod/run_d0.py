import sys; sys.path.insert(0,'/home/user/w/prod')
import prof, json, contenuti as C
from engine import *
pl=prof.piano_pezzo('D0')
P=dict(titolo=C.TITOLO,sotto=C.MATERIA+'\n'+'\n'.join(f'{k+1}. {a[0]}' for k,a in enumerate(C.ARG)),img=None,tondo=True,pagina=1)
import os
if os.path.exists('/home/user/w/img/IMG_COPERTINA.png'): P['img']='file:///home/user/w/img/IMG_COPERTINA.png'
with Browser() as br: render_scene(br,'/home/user/w/prod/cover.html',P,pl['dur'],'/home/user/w/out/sc_D0.mp4','/home/user/w/out/tmp_D0')
prof.tondo_pezzo(pl,'/home/user/w/out/tn_D0.mp4')
prof.comporre('/home/user/w/out/sc_D0.mp4','/home/user/w/out/tn_D0.mp4','/home/user/w/out/aud/D0.wav','/home/user/w/out/D0.mp4')
json.dump(dict(dur=pl['dur']),open('/home/user/w/out/D0.json','w')); print('D0',pl['dur'])
