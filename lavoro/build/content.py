import json,re
from cards import SLIDES,ACTS,BLK
S=json.load(open('/tmp/claude-0/w/trasc.json'))
LEAD=0.8
D={'D0':dict(a=0.45,b=49.9,lead=0.0),
   'D1':dict(a=51.77,b=695.4),'D2A':dict(a=699.7,b=1213.0),'D2B':dict(a=1214.7,b=1449.0),'D3':dict(a=1451.2,b=1661.6),
   'D4':dict(a=1663.85,b=1949.75),'D5':dict(a=1950.7,b=2187.4)}
SIL=json.load(open('/home/user/work/sil.json'))
def cuts(blk):
    d=D[blk]; r=[]
    for s,e in SIL:
        if e-s>2.5 and s>d['a']-0.5 and e<d['b']+0.5 and s>d['a']: r.append((s+0.5,e-0.5))
    return r
def segs(blk):
    d=D[blk]; lead=d.get('lead',LEAD); a=d['a']-lead; out=[]; cur=a
    for s,e in cuts(blk): out.append((cur,s)); cur=e
    out.append((cur,d['b'])); return out
def tp(blk,t):
    """tempo sorgente -> tempo nel pezzo"""
    d=D[blk]; a=d['a']-d.get('lead',LEAD); rem=0
    for s,e in cuts(blk):
        if t>=e: rem+=e-s
        elif t>s: rem+=t-s
    return max(0.0,t-a-rem)
def total(blk): return sum(e-s for s,e in segs(blk))
if __name__=='__main__':
    for b in D: print(b,segs(b),round(total(b),1))
