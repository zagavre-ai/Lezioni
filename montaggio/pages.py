import json
# numeri di pagina: cover 1, argomenti 2, poi per argomento: titolo, slide prof (n), approfondimento, pillola, quiz
N={1:5,2:8,3:8,4:4,5:6,6:4}   # slide prof per argomento (da build_prof)
P={'prof':{}};pg=3
for k in range(1,7):
    pg+=1  # scheda titolo
    P['prof'][k]=pg;pg+=N[k]
    P.setdefault('ap',{})[k]=pg;pg+=1
    P.setdefault('pill',{})[k]=pg;pg+=1
    P.setdefault('quiz',{})[k]=pg;pg+=1
    P.setdefault('tit',{})[k]=P['prof'][k]-1
P['gloss']=pg;pg+=1;P['riep']=pg;pg+=1;P['ver']=pg;pg+=1;P['fin']=pg
PAGES=P
