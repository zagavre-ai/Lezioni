import sys, json, os, re
sys.path.insert(0,'/home/user/work/build')
import parte, disp, contenuti as C, render
from voci import V
OUT=disp.OUT
def quizjson():
    ARG={k:a for k,(a,_) in zip(range(1,6),C.ARGS)}; Q={}
    for k in range(1,6):
        Q[f'Q{k}']={'title':f'Quiz {k} · {ARG[k]}','items':[{'p':q,'a':o[ok],'w':[x for i,x in enumerate(o) if i!=ok],'ref':f'La risposta giusta è: {o[ok]}.'} for q,o,ok in C.QUIZ[k]]}
    return Q
def verificajson():
    return {'title':'Verifica di sbarramento · Lavorazione','soglia':0.8,'items':[{'p':q,'a':o[ok],'w':[x for i,x in enumerate(o) if i!=ok],'ref':f'La risposta giusta è: {o[ok]}.'} for q,o,ok in parte.verifica_qs()]}
def main():
    Q=quizjson()
    json.dump({k:v for k,v in Q.items() if k in('Q1','Q2','Q3')},open(f'{OUT}/quiz_argomenti_Parte1.json','w'),ensure_ascii=False,indent=1)
    json.dump({k:v for k,v in Q.items() if k in('Q4','Q5')},open(f'{OUT}/quiz_argomenti_Parte2.json','w'),ensure_ascii=False,indent=1)
    json.dump(verificajson(),open(f'{OUT}/verifica_sbarramento.json','w'),ensure_ascii=False,indent=1)
    json.dump({'titolo':'Lavorazione: i compiti','esercizi':[{'testo':t} for t in parte.compiti_items()]},open(f'{OUT}/compiti.json','w'),ensure_ascii=False,indent=1)
    cov=f'{OUT}/_cover_mappe.png'
    render.snapshot('copertina.html',{'kicker':'MAPPE · LABORATORI TECNOLOGICI ED ESERCITAZIONI','title':'Lavorazione','sub':C.SUB,'image':parte.img('IMG_COPERTINA'),'items':[],'t_fine':9},6,cov)
    pages=[dict(img=cov,testo='MAPPE. Laboratori tecnologici ed esercitazioni. Lavorazione')]
    for f,t in (('A1_MAPPA_f','La standardizzazione'),('A4_MAPPA','I componenti tecnici del capo'),('A5_MAPPA','La confezionatura dei capi')):
        pages.append(dict(img=f'{OUT}/{f}.png',testo=t))
    disp.build(0,f'{OUT}/Mappe_Lavorazione.pdf',pages)
main()
