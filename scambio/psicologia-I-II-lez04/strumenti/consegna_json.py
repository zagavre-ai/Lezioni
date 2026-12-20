import json,openpyxl,sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));sys.path.insert(0,'..')
import lez,voci
O=sys.argv[1];os.makedirs(O,exist_ok=True)
q={}
for k,items in enumerate(lez.Q):
    q['Q%d'%(k+1)]=dict(title='Quiz %d · %s'%(k+1,lez.ARG[k][0]),items=[dict(p=p,a=a,w=w,ref='Slide e parlato del docente, argomento %d'%(k+1)) for p,a,w in items])
json.dump(q,open(O+'/quiz_argomenti.json','w'),ensure_ascii=False,indent=1)
wb=openpyxl.load_workbook('/tmp/claude-0/s/586711158675/scratchpad/m/PSICOLOGIA I+II/DOMANDE LEZIONE 4.xlsx');ws=wb.active;it=[]
for r in list(ws.iter_rows(values_only=True))[1:]:
    if r[0]:
        p=r[0];fix={'funziona como':'funziona come'}
        for a,b in fix.items():p=p.replace(a,b)
        it.append(dict(p=p,a=r[1],w=[x for x in r[2:5] if x]))
json.dump(dict(title='Verifica finale · La memoria',soglia=80,items=it),open(O+'/verifica_finale.json','w'),ensure_ascii=False,indent=1)
json.dump(dict(titolo='Compiti · La memoria',esercizi=[dict(testo=t) for t in voci.COMPITI]),open(O+'/compiti.json','w'),ensure_ascii=False,indent=1)
print(len(it),'domande verifica')
