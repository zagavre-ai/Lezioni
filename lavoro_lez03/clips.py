import json,subprocess,sys,os
W='/tmp/claude-0/s/951941295389/scratchpad/w/'
t=json.load(open(W+'tr/lez3.json'))
SRC=W+'mat/Lezione 3 - Marketing.mp4'
TOP=[0,60,116,160,206,280,366,len(t)]   # indici dei segmenti d'inizio argomento
def plan(k):
    a,b=TOP[k],TOP[k+1]; segs=t[a:b]
    start=max(0,segs[0]['inizio']-0.15)
    end=segs[-1]['fine']+0.35
    keep=[]; cur=start; cuts=[]
    for i in range(len(segs)-1):
        e=segs[i]['fine']; n=segs[i+1]['inizio']; g=n-e
        fin=segs[i]['testo'].rstrip()[-1:] in '.?!'
        if (fin and g>1.2) or g>2.5:
            tgt=0.6 if fin else 1.0
            keep.append((cur,e+tgt/2)); cur=n-tgt/2; cuts.append((round(e,2),round(g,2),tgt))
    keep.append((cur,end))
    return keep,cuts
def mappa(keep):
    """funzione originale->tempo clip"""
    acc=0; m=[]
    for a,b in keep: m.append((a,b,acc)); acc+=b-a
    return m,acc
if __name__=='__main__':
    out={}
    for k in range(7):
        keep,cuts=plan(k); m,d=mappa(keep); out[k]={'keep':keep,'dur':d,'tagli':cuts}
        print(k+1,round(d,1),'tagli',len(cuts),'risparmio',round(sum(c[1]-c[2] for c in cuts),1))
    json.dump(out,open('plan.json','w'))
