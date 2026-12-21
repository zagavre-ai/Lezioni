import sys,json,time; sys.path.insert(0,'/home/user/w/b')
from prof import *
from PIL import Image,ImageDraw
m=Image.new('L',(124,124),0); ImageDraw.Draw(m).ellipse((0,0,123,123),fill=255); m.save(f'{B}/mask.png')
from story import TIT
cuts=[1.85,180.1,239.17,418.47,495.05,711.95,921.45,1618.25,1864.69,1971.75,2174.13,2633.39,2996.93,3242.41,3335.41]
tit=['',TIT[0],TIT[0],TIT[0],TIT[1],TIT[1],TIT[1],TIT[2],TIT[2],TIT[2],TIT[3],TIT[3],TIT[3],TIT[3]]
cov={'mode':'cover','dark':False,'title':'Tagli e piazzamento','img':f'{W}/img/IMG_COPERTINA.png','lines':[],'beats':[],'page':1,'teacher':True}
try:
    from scenes import img; cov['img']=img('IMG_COPERTINA')
except Exception as e: print(e)
from order import pages
PG=pages(); PG={**PG[1],**PG[2]}
res={}; t=time.time()
for i in range(14):
    n=f'D{i:02d}'
    r=prof_piece(n,cuts[i],cuts[i+1],tit[i],PG[n],cover=dict(cov,page=PG[n]) if i==0 else None)
    res[n]={'dur':r['dur'],'pages':r['pages'],'a':cuts[i],'b':cuts[i+1]}
    json.dump(res,open(f'{W}/prof_res.json','w')); print(n,r['dur'],r['pages'],time.time()-t,flush=True)
