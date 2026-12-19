import sys, json, re, subprocess
sys.path.insert(0,'/home/work/lib')
from finale import *
P=int(sys.argv[1]); offs=json.load(open(f'/home/work/fin/offs{P}.json')); L=PARTI[P]['prima']
d={k:dur(path(k)) for k in L}; tl=[]
for k,o in offs:
    m=re.fullmatch(r'tit(\d)',k)
    if m: tl.append([f'T{m.group(1)}',round(o,3),d[k]])
    m=re.fullmatch(r'quiz(\d)',k)
    if m: tl.append([f'Q{m.group(1)}',round(o,3),d[k]])
    if re.fullmatch(r'T\d',k): tl.append([f'D{k[1:]}',round(o,3),d[k]])
    if k in ('ver',): tl.append(['V',round(o,3),d[k]])
    if k=='sigf': tl.append(['SF',round(o,3),d[k]])
    if k in('gloss','rfin','cop','spieg'): tl.append([{'gloss':'GL','rfin':'RF','cop':'CP','spieg':'SP'}[k],round(o,3),d[k]])
json.dump(tl,open(f'/home/work/fin/timeline_Parte{P}.json','w'),indent=0)
Q=json.load(open('/home/work/fin/quiz_argomenti.json'))
json.dump({k:v for k,v in Q.items() if f'T{k[1:]}' in [x[0] for x in tl]},open(f'/home/work/fin/quiz_Parte{P}.json','w'),ensure_ascii=False,indent=1)
print(sottotitoli(P,offs,f'/home/work/fin/Scienza_alimentazione_Lez3_Parte{P}.vtt'),'cue')
