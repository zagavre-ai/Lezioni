import json, openpyxl, sys
sys.path.insert(0,'/tmp/w/b')
import dati2
O='/tmp/w/out'
wb=openpyxl.load_workbook('/tmp/w/m/PSICOLOGIA I+II/DOMANDE LEZIONE 11.xlsx'); ws=wb.active
V=[]
for r in list(ws.iter_rows(values_only=True))[1:]:
    if r[0]: V.append({"p":r[0].strip(),"a":r[1].strip(),"w":[x.strip() for x in r[2:5] if x]})
json.dump(V,open(f'{O}/verifica.json','w'),ensure_ascii=False,indent=1)
json.dump(dati2.QUIZ,open(f'{O}/quiz_argomenti.json','w'),ensure_ascii=False,indent=1)
json.dump({"titolo":"La comunicazione","esercizi":[{"testo":t} for t in dati2.COMPITI]},open(f'{O}/compiti.json','w'),ensure_ascii=False,indent=1)
print(len(V), [len(q['items']) for q in dati2.QUIZ.values()])
