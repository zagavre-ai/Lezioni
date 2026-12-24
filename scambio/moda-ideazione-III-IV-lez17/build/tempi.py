# -*- coding: utf-8 -*-
# Tempi di inizio di ogni card = inizio della frase corrispondente detta dalla prof (assegnati a mano sulla trascrizione).
import json,re
from units import units
from align import norm,parole
T=json.load(open('/work/lez17/trascr.json'))
def seg_words(i):
    out=[];cur=None
    for t,w in T[i]['parole']:
        if w.startswith(' ') or cur is None:
            if cur: out.append(cur)
            cur=[t,w.strip()]
        else: cur[1]+=w
    if cur: out.append(cur)
    return out
SPEC=[2,4,15,17,24,33,34,37,43,46,50,51,52,59,65,66,67,69,71,73,"74",75,80,82,84,86,
 97,98,99,100,"100:calzature",101,103,105,107,110,"110:gorg",115,120,122,"122:corpetto#2",124,126,128,
 "128:inglese",130,133,135,138,139,141,142,143,144,145,"145:puritani",148,149,151,155,156,
 161,162,"163:corpetto",169,171,175,178,180,"180:calzature",
 182,183,187,"188:labbigl",189,"189:falde",190,191,"191:stivali",192,193,194,196,200,202,204,206,
 211,214,215,217,220,222,223,"223:cerimonia",225,227,229,230,232,
 236,"236+7","236+12",237,239,241,243,245,"245:elementi","245+12",246,248,250,251]
def tempo(sp):
    if isinstance(sp,int): return seg_words(sp)[0][0]
    m=re.match(r'^(\d+)(?:([:+])(.+))?$',sp)
    i=int(m.group(1))
    if m.group(2)=='+': return seg_words(i)[0][0]+float(m.group(3))
    if m.group(2)==':':
        st,_,n=m.group(3).partition('#'); n=int(n or 1); k=0
        for t,w in seg_words(i):
            if norm(w).startswith(norm(st)):
                k+=1
                if k==n: return t
        raise SystemExit('non trovato '+sp)
    return seg_words(i)[0][0]
def units_t():
    U=units(); assert len(U)==len(SPEC),(len(U),len(SPEC))
    for u,s in zip(U,SPEC): u['t0']=round(tempo(s),2)
    return U
if __name__=='__main__':
    U=units_t(); last=0
    for i,u in enumerate(U):
        flag='  <<ORDINE' if u['t0']<last else ''
        last=u['t0']; print(i,'%.1f'%u['t0'],'s%d'%u['slide'],u['text'][:50],flag)
