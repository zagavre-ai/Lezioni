import json,subprocess,sys
S=json.load(open('trasc.json'))
def segs(a,b): return [x for x in S if x['inizio']>=a and x['fine']<=b]
PIECES={ # nome: (a,b)  finestre sui segmenti
 'intro':(0,70.2),'t1':(72.3,605.4),'t2a':(606,764.5),'t2b':(835.5,1098.3),
 't3a':(765,832.6),'t3b':(1099.8,1289.2),'t4':(1289.7,1505.6),'end':(1506.2,1608.4)}
PL=0.15  # taglio 0,15 s prima della frase che segue
def piece(n):
    a,b=PIECES[n]; g=segs(a,b)
    i0=S.index(g[0]);i1=S.index(g[-1])
    prev=S[i0-1]['fine'] if i0>0 else 0.0; nxt=S[i1+1]['inizio'] if i1+1<len(S) else 1e9
    st=max(prev+0.08,g[0]['parole'][0][0]-0.7); en=min(nxt-0.08,g[-1]['fine']+0.7)
    # taglia le pause >2.5 s interne: tieni 0,5 s per lato
    iv=[];cur=st
    for x,y in zip(g,g[1:]):
        gap=y['inizio']-x['fine']
        if gap>2.5:
            iv.append((cur,x['fine']+0.5)); cur=y['parole'][0][0]-0.5
    iv.append((cur,en)); return g,iv
if __name__=='__main__':
    out={}
    for n in PIECES:
        g,iv=piece(n); out[n]=iv
        last=' '.join(g[-1]['testo'].split()[-8:])
        print(n,[(round(a,2),round(b,2)) for a,b in iv],'| fine:',last)
    json.dump(out,open('pieces.json','w'))
