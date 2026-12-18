# quiz_argomenti.json, verifica_finale.json dal materiale del prof
import json,openpyxl
from lib import *
q=json.load(open(D+'quiz_argomenti_lez02.json'))
out={}
for k,v in q.items():
    its=[]
    for it in v['items']:
        its.append({'p':it['p'],'a':it['a'],'w':it['w'],'e':it.get('e') or it.get('ref',''),'ref':it.get('ref','')})
    out[k]={'title':v['title'],'items':its}
json.dump(out,open(B+'quiz_argomenti.json','w'),ensure_ascii=False,indent=1)
ws=openpyxl.load_workbook(D+'DOMANDE.LEZIONE.2.1.xlsx').active
dom=[]
for n,r in enumerate(ws.iter_rows(min_row=2,values_only=True),1):
    if not r[0]:continue
    dom.append({'n':n,'p':r[0].strip(),'a':r[1].strip(),'w':[x.strip() for x in r[2:5] if x]})
json.dump({'titolo':f"Verifica finale · Psicologia · {TITOLO}",'domande':dom},open(B+'verifica_finale.json','w'),ensure_ascii=False,indent=1)
print(len(out),[len(v['items']) for v in out.values()],len(dom))
# controllo: ogni quiz ha 5 domande, 3 sbagliate
for k,v in out.items():
    for it in v['items']:
        assert len(it['w'])==3,(k,it['p'])
