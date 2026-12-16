import json
S=json.load(open('/tmp/claude-0/s/954063192707/scratchpad/lez8/trasc.json'))
# parole piatte
W=[]
for si,s in enumerate(S):
    cur=None
    for t,w in s['parole']:
        if cur is None or w.startswith(' '):
            if cur: W.append(tuple(cur))
            cur=[t,w.strip(),si]
        else: cur[1]+=w
    if cur: W.append(tuple(cur))
# tempo di fine parola: approx = inizio parola successiva nello stesso segmento, altrimenti fine segmento
def wend(k):
    t,w,si=W[k]
    if k+1<len(W) and W[k+1][2]==si: return min(W[k+1][0],t+0.8)
    return S[si]['fine']
# blocchi: (nome, seg_inizio, seg_fine, argomento, parte, (opz) fine_dopo_parola, inizio_da_parola)
B=[("intro",0,3),
("p1a",4,62),("p1b",63,80),("p1c",81,136),("p1d",137,160),
("p2a",161,175),("p2b",176,198),("p2c",199,222),
("p3a",223,237),("p3b",238,252),("p3c",253,273),("p3d",274,314),
("p4a",315,"340:salvaggina"),("p4b","340:Ritornando",362),("p4c",363,375)]
def widx(si,key):
    for k,(t,w,s2) in enumerate(W):
        if s2==si and key.lower() in w.lower(): return k
    raise Exception(key)
def first_word(si): return next(k for k,x in enumerate(W) if x[2]==si)
def last_word(si): return max(k for k,x in enumerate(W) if x[2]==si)
def bound(a,start=True):
    if isinstance(a,str):
        si,key=a.split(':'); return widx(int(si),key)
    return first_word(a) if start else last_word(a)
out=[]
for b in B:
    n,a,e=b[:3]
    ka=bound(a,True); ke=bound(e,False)
    t0=W[ka][0]-0.15; t1=wend(ke)+0.25
    # limita al punto medio con parola precedente/successiva
    if ka>0: t0=max(t0,(wend(ka-1)+W[ka][0])/2)
    if ke+1<len(W): t1=min(t1,(wend(ke)+W[ke+1][0])/2)
    # pause lunghe interne >1.2 -> sotto-blocchi
    subs=[];cs=t0
    for k in range(ka,ke):
        gap=W[k+1][0]-wend(k)
        if gap>1.2:
            subs.append((cs,wend(k)+0.3)); cs=W[k+1][0]-0.3
    subs.append((cs,t1))
    out.append(dict(nome=n,t0=t0,t1=t1,subs=[(round(a,3),round(b,3)) for a,b in subs],fin=' '.join(w for _,w,_ in W[max(ka,ke-7):ke+1]),
       fin_ok=W[ke][1].rstrip()[-1] in '.?!'))
json.dump(out,open('blocks.json','w'),ensure_ascii=False,indent=0)
tot=0
for o in out:
    d=sum(b-a for a,b in o['subs']); tot+=d
    print(o['nome'],round(o['t0']),round(o['t1']),len(o['subs']),round(d),o['fin_ok'],'|',o['fin'][-60:])
print(tot/60)
