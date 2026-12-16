import json
S=json.load(open('slides.json'))
pg=1; P={'COP':1}; pg=2
for k in ['T1','T2','T3','T4','T5','T6']:
    P[k+'_TIT']=pg;pg+=1
    for s in S:
        if s['top']==k: s['pagina']=pg;pg+=1
    P[k+'_APP']=pg;pg+=1
    if k!='T4': P[k+'_MAP']=pg;pg+=1
    P[k+'_RIP']=pg;pg+=1
    P[k+'_QUIZ']=pg;pg+=1
for n in ['GLOSS','RIPFIN','MAPFIN','VERIFICA']: P[n]=pg;pg+=1
P['tot']=pg-1
json.dump(S,open('slides.json','w'),ensure_ascii=False,indent=0); json.dump(P,open('pagine.json','w'))
print(P)
