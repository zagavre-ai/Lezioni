# ricostruisce per ogni slide della prof: pagina, inizio relativo al pezzo, durata (stessa logica di make_prof.scene_arg)
import json
from make_prof import *
def index():
    res={}
    for k in range(1,7):
        A,B=CUTS[k],CUTS[k+1]
        if k==6:B=frame(1511.6)
        D=newt(B)-newt(A);D=round(D*30)/30
        rel=lambda o:newt(o)-newt(A)
        sl=group([c for c in C if c['arg']==k],0);L=[]
        for j,s in enumerate(sl):
            t0=0 if j==0 else rel(s[0]['t'])-0.15
            t1=D if j==len(sl)-1 else rel(sl[j+1][0]['t'])-0.15
            L.append({'pagina':PAGES['prof'][k]+j,'t0':round(t0,3),'dur':round(round((t1-t0)*30)/30,3),'cards':[round(rel(c['t'])-t0,2) for c in s],'maxcard':max([round(rel(sl[j][i+1]['t'])-rel(sl[j][i]['t']),1) for i in range(len(s)-1)]+[0]),'reg':s[0]['reg'],'testi':[c['testo'] for c in s]})
        res[k]=L
    json.dump(res,open('out/slides_index.json','w'),ensure_ascii=False,indent=1)
    return res
if __name__=='__main__':
    r=index();print({k:[(x['pagina'],round(x['dur'])) for x in v] for k,v in r.items()})
