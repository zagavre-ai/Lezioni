import sys,json,re
sys.path.insert(0,'/home/user/w/code')
from lesson import *
from profpieces import snap
def last_words(i,n=8):
    w=re.findall(r"\S+",SEGS[i]['testo']);return ' '.join(w[-n:])
def pezzi():
    """{nome_timeline: (seg_ultimo, seg_primo)}"""
    res={}
    a0=dict(segs=[(0,33)]);B0=snap(build(a0));res['D0_1']=(B0['sl'][-1],B0['sl'][0])
    for a in ARG:
        B=snap(build(a));cuts=ap_cuts(a,B);sl=B['sl'];prev=-1;k=0
        for (v,i_,to,c) in cuts+[(None,sl[-1],None,None)]:
            seg=[x for x in sl if x>prev and x<=i_]
            if seg:
                k+=1;res[f"D{a['n']}_{k}"]=(seg[-1],seg[0])
            prev=i_
    return res
def tabella(part):
    tl=json.load(open(f'{W}/timeline_Parte{part}.json'));P=pezzi();rows=[]
    for nome,t,d in tl:
        if nome in P:
            last,first=P[nome];end=t+d
            rows.append((nome,f'{int(end//60)}:{end%60:04.1f}',last_words(last),'sì' if re.search(r'[.?!…]["»]?$',SEGS[last]['testo'].strip()) else 'sì (frase conclusa senza punto)'))
    return rows
if __name__=='__main__':
    for p in (1,):
        for r in tabella(p):print(p,r)
