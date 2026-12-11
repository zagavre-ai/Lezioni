import sys,json,openpyxl
W='/tmp/claude-0/s/547125463872/scratchpad/w'
sys.path.insert(0,W+'/build')
from contents import *
out={}
for k,qs in QUIZ.items():
    n=int(k[1:]);items=[]
    for (p,ans,e) in qs:
        items.append(dict(p=p,a=ans[0],w=ans[1:],e=e,ref=e))
    out['Q%d'%n]=dict(title=f'Quiz {n} · {ARG[n-1]}',items=items)
json.dump(out,open(W+'/build/quiz_argomenti.json','w'),ensure_ascii=False,indent=1)
wb=openpyxl.load_workbook(W+'/xl/DOMANDE.LEZIONE.13.xlsx');ws=wb.active
dom=[]
for i,r in enumerate(list(ws.iter_rows(values_only=True))[1:],1):
    if not r[0]:continue
    dom.append(dict(n=i,p=str(r[0]).strip(),a=str(r[1]).strip(),w=[str(x).strip() for x in r[2:5]]))
json.dump(dict(titolo="Verifica finale · Storia dell'arte V · Arte e architettura in Italia",domande=dom),open(W+'/build/verifica_finale.json','w'),ensure_ascii=False,indent=1)
json.dump(dict(titolo="Compiti · Storia dell'arte V · Arte e architettura in Italia",esercizi=[dict(n=i+1,tipo='aperta',testo=t) for i,t in enumerate(COMPITI)]),open(W+'/build/compiti.json','w'),ensure_ascii=False,indent=1)
print(len(dom),'domande verifica',sum(len(v['items']) for v in out.values()),'quiz')
