import json,sys
sys.path.insert(0,'.')
from vt import sentences
from slides_data import ARG
items=[]
for i in range(1,5):
    S,D=sentences(f'P{i}_RIPASSO')
    LEAD=1.2;dur=LEAD+D+2.2
    caps=[[round(a+LEAD,2),round(b+LEAD,2),s] for s,a,b in S[1:]]
    caps[0][0]=round(caps[0][0],2)
    t=ARG[i-1];tfs=84 if len(t)<=30 else max(52,int(84*30/len(t)))
    items.append([json.dumps({'type':'repaso','kicker':'Pillola di ripasso','big':'RIPASSO','topic':t,'tfs':tfs,'caps':caps,'dur':round(dur,2)},ensure_ascii=False),f'schede/R{i}.mp4',15])
S,D=sentences('RIPASSO_FIN')
items.append([json.dumps({'type':'final','kicker':'Scienze umane · La religione nella società contemporanea','l1':'RIEPILOGO','l2':'FINALE','items':[[a,''] for a in ARG],'sub':'Ripassiamo insieme ciò che abbiamo imparato.','dur':round(1.0+D+2.0,2)},ensure_ascii=False),'schede/RF.mp4',15])
S,D=sentences('VERIFICA')
items.append([json.dumps({'type':'quiz','topic':'Verifica finale','tfs':84,'act':'Verifica','pts':"10 domande · per continuare almeno l'80%",'dur':round(1.0+D+1.5,2)},ensure_ascii=False),'schede/VER.mp4',30])
items.append([json.dumps({'type':'final','kicker':'Scienze umane','l1':'COMPITI','l2':'','items':[['I compiti del docente',''],['Svolgi e premi Consegna','']],'sub':'Leggi con attenzione ogni compito.','dur':3.5},ensure_ascii=False),'schede/COMPITI.mp4',15])
json.dump(items,open('schede/specs2.json','w'),ensure_ascii=False)
print([ (json.loads(x[0])['dur']) for x in items])
