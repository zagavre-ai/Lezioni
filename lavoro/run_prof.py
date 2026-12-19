import sys
from build2 import *
PAGES={'A1':3,'A2':8,'A3':12,'A4':17}
# intro: copertina con il prof
cp=WD+'png/cover_cam.png'; cover_png(True).convert('RGBA').save(cp); cover_args_layer()
im=Image.open(cp).convert('RGBA'); im.alpha_composite(cover_args_layer()); im.save(cp)
out,D,cam=prof_clip('INTRO',[(cp,[],0,99999)]); print('INTRO',D,flush=True)
info={'INTRO':D}
for k,a in (('A1',1),('A2',2),('A3',3),('A4',4)):
    sc,p=screen_pngs(k,PAGES[k],a)
    out,D,cam=prof_clip(k,sc); info[k]=D; print(k,D,'pagine fino a',p,flush=True)
    os.remove(cam)
STATE['prof_dur']=info; STATE.setdefault('pagine',{}).update({k:v for k,v in PAGES.items()})
json.dump(STATE,open(WD+'state.json','w'),ensure_ascii=False,indent=1)
open(WD+'prof.ok','w').write('ok')
