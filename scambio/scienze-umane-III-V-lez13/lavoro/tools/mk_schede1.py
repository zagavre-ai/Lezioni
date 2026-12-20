import sys;sys.path.insert(0,'/home/user/lav/tools')
from schede import render_many
import os
os.makedirs('/home/user/lav/build/sch',exist_ok=True)
A=[("Che cos'è la stratificazione sociale",["Che cos'è la","stratificazione sociale"],"Schiavitù · Caste · Classi e ceti"),
 ("Le teorie sulla stratificazione",["Le teorie sulla","stratificazione"],"Marx · Weber · Funzionalismo"),
 ("La stratificazione in epoca contemporanea",["La stratificazione","in epoca contemporanea"],"Classi medie · Mobilità sociale"),
 ("La povertà",["La povertà"],"Assoluta · Relativa · Fluttuante")]
it=[]
for i,(t,l,ex) in enumerate(A,1):
    fs=128 if max(map(len,l))<=17 else (108 if max(map(len,l))<=21 else 92)
    if len(l)==1: fs=150
    it.append(({'type':'title','num':'%02d'%i,'total':4,'lines':l,'ex':ex,'fs':fs,'lineY':720,'dur':3.2},f'/home/user/lav/build/sch/T{i}.mp4',30))
    it.append(({'type':'quiz','topic':t,'tfs':(84 if len(t)<=22 else max(54,int(84*22/len(t)))),'act':f'Quiz {i}','pts':"5 domande · per continuare almeno l'80%",'dur':4.9},f'/home/user/lav/build/sch/Q{i}.mp4',30))
render_many(it)
it=[({'type':'quiz','kick':'Pausa del video · Verifica','topic':'Verifica finale','tfs':84,'act':'Verifica','pts':"10 domande · per continuare almeno l'80%",'dur':4.9},'/home/user/lav/build/sch/VER.mp4',30),
 ({'type':'quiz','kick':'Compiti del docente','topic':'Svolgi e consegna','tfs':84,'act':'Compiti','ghost':'✎','pts':'Quattro compiti da consegnare','hint':'Svolgi i compiti e premi <b class=cy>Consegna</b>','dur':3.6},'/home/user/lav/build/sch/CI.mp4',30)]
render_many(it)
