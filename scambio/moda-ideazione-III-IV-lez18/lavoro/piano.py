import json
L='/tmp/claude-0/s/859877325679/scratchpad/lez/'
asr=json.load(open(L+'trasc.json'))
F=1/30
def q(t): return round(t/F)*F
# (tipo, nome, ultimo segmento prima del taglio, primo segmento dopo, taglio a metà segmento: tempo originale opzionale)
CUTS=[('A','A1_COTONI',27,28),('A','A1B_WATTEAU',99,100),('T',2,111,112),('A','A2_ROCOCO',153,154),
      ('T',3,'mid160',None),('A','A3_NEOCLASSICO',184,186),('A','A3B_BAUTA',226,227),
      ('T',4,263,264),('A','A4_SANSCULOTTES',281,282),('T',5,309,310),('A','A5_CONSOLATO',316,317)]
def ends(k): return asr[k]['fine']
def starts(k): return asr[k]['inizio']
cutpts=[]  # (fine_pezzo, inizio_pezzo_dopo)
for tipo,nome,a,b in CUTS:
    if a=='mid160':
        t=1508.88
        cutpts.append((t,t)); continue
    e=min(ends(a)+0.45, starts(a+1)-0.05) if b!=a+1 else min(ends(a)+0.45,starts(b)-0.15)
    e=max(e,ends(a)+0.05)
    s=starts(b)-0.15
    cutpts.append((e,s))
pieces=[];prev=0.0
for (e,s),c in zip(cutpts,CUTS):
    pieces.append((prev,e,c)); prev=s
pieces.append((prev,asr[-1]['fine']+0.4,None))
out=[];cum=0;allkeep=[]
for (a,b,c) in pieces:
    a=q(a);b=q(b)
    segs=[k for k in range(len(asr)) if asr[k]['fine']>a and asr[k]['inizio']<b]
    keep=[];cur=a
    for x,y in zip(segs[:-1],segs[1:]):
        gap=asr[y]['inizio']-asr[x]['fine']
        if gap>1.2 and asr[y]['inizio']<b and asr[x]['fine']>a:
            keep.append((cur,q(asr[x]['fine']+0.3)));cur=q(asr[y]['inizio']-0.3)
    keep.append((cur,b))
    st=cum
    mp=[]
    for (x,y) in keep: mp.append((x,y,cum)); cum+=y-x
    allkeep+=keep
    out.append({'a_orig':a,'b_orig':b,'a':st,'b':cum,'cut':c and {'tipo':c[0],'nome':c[1]},'map':mp})
json.dump({'pezzi':out,'keep':allkeep,'tot':cum},open('piano.json','w'))
def newt(t):
    for p in out:
        if p['a_orig']-1e-6<=t<=p['b_orig']+1e-6:
            for x,y,c in p['map']:
                if t<=y+1e-6: return c+max(0,t-x)
            return p['b']
    return None
if __name__=='__main__':
    print('prof pulita',round(cum,1),'s; intervalli',len(allkeep))
    for p in out: print(round(p['a'],1),round(p['b'],1),round(p['b']-p['a'],1),p['cut'])
