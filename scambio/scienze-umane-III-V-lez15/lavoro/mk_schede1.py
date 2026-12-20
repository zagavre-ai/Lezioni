import json,sys
sys.path.insert(0,'.')
from slides_data import ARG
def righe(t):
    if len(t)<=16: return [t],150,600
    w=t.split(); best=None
    for i in range(1,len(w)):
        a,b=' '.join(w[:i]),' '.join(w[i:]); m=max(len(a),len(b))
        if best is None or m<best[0]: best=(m,[a,b])
    m=best[0]; fs=128 if m<=17 else (108 if m<=21 else 92)
    return best[1],fs,720
CHIP=["Tipologie · Approcci · Tratti","Comte · Marx · Durkheim · Weber","Laicizzazione · Secolarizzazione","Fondamentalismo · Internet"]
items=[]
for i,t in enumerate(ARG,1):
    l,fs,ly=righe(t)
    items.append([json.dumps({'type':'title','num':f'{i:02d}','total':4,'lines':l,'ex':CHIP[i-1],'fs':fs,'lineY':ly,'dur':3.0},ensure_ascii=False),f'schede/T{i}.mp4',30])
    tfs=84 if len(t)<=22 else max(52,int(84*22/len(t)))
    items.append([json.dumps({'type':'quiz','topic':t,'tfs':tfs,'act':f'Quiz {i}','pts':"5 domande · per continuare almeno l'80%",'dur':5.0},ensure_ascii=False),f'schede/Q{i}.mp4',30])
items.append([json.dumps({'type':'quiz','topic':'Verifica finale','tfs':84,'act':'Verifica','pts':"10 domande · per continuare almeno l'80%",'dur':5.0},ensure_ascii=False),'schede/VER.mp4',30])
json.dump(items,open('schede/specs1.json','w'),ensure_ascii=False)
