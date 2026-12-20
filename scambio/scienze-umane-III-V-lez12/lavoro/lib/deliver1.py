import sys,os,json,re;sys.path.insert(0,'/home/user/w/lib')
from plan import *
import openpyxl,subprocess
D='/home/user/w/out/';os.makedirs(D,exist_ok=True)
# compiti
txt=subprocess.run(['pdftotext','-layout','/home/user/w/src/compiti.pdf','-'],capture_output=True,text=True).stdout
items=re.split(r'\n\s*\d\)\s*',txt)[1:]
es=[{'testo':re.sub(r'\s+',' ',x).strip()} for x in items]
json.dump({'titolo':'Compiti','esercizi':es},open(D+'compiti.json','w'),ensure_ascii=False,indent=1)
print(len(es),es[0]['testo'][:60])
# quiz in formato kit
Q=json.load(open('/home/user/w/dati/quiz_argomenti.json'));ARG=['Le norme sociali','Le istituzioni, gli status e i ruoli','Le organizzazioni e la burocrazia','La devianza','Le teorie sulla devianza','Il controllo sociale e le istituzioni totali']
out={}
for i,n in enumerate(ARG,1):
    items=[]
    for q in Q[str(i)]:
        a=q['risposte'][q['corretta']];w=[r for k,r in enumerate(q['risposte']) if k!=q['corretta']]
        items.append({'p':q['domanda'],'a':a,'w':w,'ref':a})
    out['Q%d'%i]={'title':'Quiz · %s'%n,'items':items}
wb=openpyxl.load_workbook('/home/user/w/src/DOMANDE LEZIONE 12.xlsx');ws=wb.active;vi=[]
for r in list(ws.iter_rows(values_only=True))[1:]:
    if r[0]:vi.append({'p':r[0],'a':r[1],'w':[r[2],r[3],r[4]],'ref':r[1]})
out['V']={'title':'Verifica · Verifica finale','items':vi,'soglia':0.8}
json.dump(out,open(D+'quiz_argomenti.json','w'),ensure_ascii=False,indent=1);print(len(vi),'domande verifica')
