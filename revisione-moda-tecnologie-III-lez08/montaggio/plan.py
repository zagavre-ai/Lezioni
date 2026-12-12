import json,math,sys
M='/home/user/work/mat'
S=json.load(open(M+'/card_frasi.json'));IM=json.load(open(M+'/imgmap.json'));P=json.load(open(M+'/pause.json'))
DUR=3109.13
def s_of_f(fidx):   # indice S del primo frammento con src>=fidx
    for x in S:
        if x['src']>=fidx:return x['i']
    return len(S)
def cut(si):
    if si>=len(S): return DUR
    T=S[si]['t0']
    c=[p for p in P if p[0]<=T+0.1 and p[0]+p[1]>=T-0.8 and p[1]>=0.28]
    if c:
        p=c[-1];return round(p[0]+p[1]/2,2),True
    return round(T-0.25,2),False
ARG=[ # titolo, F start, F end(incl), F insert-before (None = fine)
 ('Classificare e denominare i tessuti',0,35,23),
 ('Tessuti con effetti minuti',36,82,None),
 ('Tessuti rigati e scozzesi',83,139,132),
 ('Tessuti traforati',140,168,None),
 ('Tessuti a pelo',169,221,193),
 ('Tessuti a coste, operati e jacquard',222,270,238),
 ('Leggeri, increspati, rustici ed elasticizzati',271,316,286)]
pieces=[];warn=[]
def c2(si):
    r=cut(si)
    if isinstance(r,float): return r,False
    return r
for k,(tit,fa,fb,fi) in enumerate(ARG,1):
    sa=s_of_f(fa);sb=s_of_f(ARG[k][1]) if k<len(ARG) else len(S)
    ta=0.0 if k==1 else cut(sa)[0]
    tb=DUR if k==len(ARG) else cut(sb)[0]
    for si in (sa,sb):
        if si<len(S) and not cut(si)[1]: warn.append(('niente pausa al taglio',k,si,S[si]['t0']))
    if fi is None:
        pieces.append(dict(arg=k,titolo=tit,part=0,s0=sa,s1=sb,a=ta,b=tb,insert_after=True))
    else:
        sm=s_of_f(fi);tm,ok=cut(sm)
        if not ok: warn.append(('niente pausa al taglio inserto',k,sm,S[sm]['t0']))
        pieces.append(dict(arg=k,titolo=tit,part=1,s0=sa,s1=sm,a=ta,b=tm,insert_after=True))
        pieces.append(dict(arg=k,titolo=tit,part=2,s0=sm,s1=sb,a=tm,b=tb,insert_after=False))
# pause da accorciare nei pezzi
for p in pieces:
    rng=[];cur=p['a']
    for ps,pd in P:
        if pd>1.2 and p['a']<ps and ps+pd<p['b']:
            rng.append((cur,round(ps+0.3,3)));cur=round(ps+pd-0.3,3)
    rng.append((cur,p['b']));p['ranges']=rng
    p['durata']=round(sum(b-a for a,b in rng),2)
json.dump(pieces,open(M+'/pieces.json','w'),ensure_ascii=False,indent=0)
for p in pieces:print(p['arg'],p['part'],p['s0'],p['s1'],p['a'],p['b'],p['durata'],len(p['ranges']))
print('tot prof',round(sum(p['durata'] for p in pieces)/60,2),'min','warn',warn)
