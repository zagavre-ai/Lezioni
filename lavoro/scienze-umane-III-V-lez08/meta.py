# -*- coding: utf-8 -*-
import json, random, openpyxl, sys
sys.path.insert(0,'/home/user/lav/src')
import contenuto as c
L='/home/user/lav/'
def mix(a,w,seed): 
    o=[a]+list(w); random.Random(seed).shuffle(o); return o
quiz={}
for k,t in c.ARGS:
    items=[]
    for i,(p,a,w) in enumerate(c.QUIZ[k]):
        items.append({"p":p,"a":a,"w":w,"ref":f"{p} {a}."})
    quiz[f"Q{k}"]={"title":f"Quiz {k} · {t}","items":items}
json.dump(quiz,open(L+'quiz_argomenti.json','w'),ensure_ascii=False,indent=1)
ws=openpyxl.load_workbook(L+'mat/DOMANDE LEZIONE 8.xlsx').active
it=[]
for r in list(ws.iter_rows(values_only=True))[1:]:
    q=str(r[0]).strip().replace('potlác','potlàc'); a,w=str(r[1]).strip(),[str(x).strip() for x in r[2:5]]
    it.append({"p":q,"a":a,"w":w,"ref":f"{q} {a}."})
json.dump({"title":"Verifica finale · Sistemi economici e politici","soglia":0.8,"items":it},open(L+'verifica_finale.json','w'),ensure_ascii=False,indent=1)
json.dump({"titolo":"Compiti · Sistemi economici e politici","esercizi":[{"testo":t} for t in c.COMPITI]},open(L+'compiti.json','w'),ensure_ascii=False,indent=1)
print(len(quiz),len(it))
