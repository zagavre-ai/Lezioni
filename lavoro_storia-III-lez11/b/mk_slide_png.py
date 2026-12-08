import sys,json,os
sys.path.insert(0,'/home/user/w/b')
import gfx,piano
D='/home/user/w/b/png'; os.makedirs(D,exist_ok=True)
L=[];pages={}
n=1
# numero di pagina progressivo per slide (cover=1)
ordine=['cover','s2a','s2b','s3a','s4a','s3b','s3c','s4b','s5','s6','s7a','s7b','s8','s9']
for sid in ordine:
    n+=0
    if sid=='cover': continue
    tit,keys,tt,kw=piano.SL[sid]
    pg=ordine.index(sid)+1
    pages[sid]=pg
    cards=[piano.C[k] for k in keys]
    sect=[a for a in piano.ARG if sid in {1:['s2a','s2b','s3a'],2:['s4a','s3b','s3c','s4b','s5'],3:['s6','s7a','s7b'],4:['s8','s9']}[a[0]]][0]
    label=f"{sect[0]:02d} · {sect[1]}"
    for on in [None]+list(range(len(cards))):
        name=f"{sid}_{'x' if on is None else on}"
        open(f'{D}/{name}.html','w').write(gfx.slide(pg,label,tit,cards,on,kw))
        L.append(dict(html=f'{D}/{name}.html',png=f'{D}/{name}.png'))
json.dump(L,open('/home/user/w/b/png/lista.json','w'))
json.dump(pages,open('/home/user/w/b/png/pages.json','w'))
print(len(L))
