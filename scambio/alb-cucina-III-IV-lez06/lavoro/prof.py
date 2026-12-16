# Per ogni argomento: EDL (pause tra frasi oltre 1,2 s -> 0,6 s), audio pulito e tondo ripulito (mp4 senza audio) + mappa tempi originale->pezzo
import json,subprocess,os,sys,re
S=json.load(open('../w/trasc.json'))
O='../w/orig.mp4'
B={'T1':(0,101),'T2':(104,165),'T3':(166,243),'T4':(244,319),'T5':(320,406),'T6':(407,len(S)-2)}
def edl(a,b):
    keep=[];cur=S[a]['inizio']-0.15;cuts=[]
    for i in range(a,b):
        g=S[i+1]['inizio']-S[i]['fine']
        if g>1.2 and re.search(r'[.?!]["»]?\s*$',S[i]['testo']) and not S[i]['testo'].rstrip().endswith('...'):
            e=S[i]['fine']+0.3; n=S[i+1]['inizio']-0.3
            keep.append((cur,e)); cur=n; cuts.append((round(S[i]['fine'],2),round(g,2)))
    keep.append((cur,S[b]['fine']+0.15))
    return keep,cuts
if __name__=='__main__':
    out={}
    for k,(a,b) in B.items():
        keep,cuts=edl(a,b); t=0;mp=[]
        for s,e in keep: mp.append((round(s,3),round(e,3),round(t,3))); t+=e-s
        out[k]={'keep':mp,'dur':round(t,3),'cuts':cuts,'a':a,'b':b}
        print(k,'durata',round(t/60,2),'min; pause accorciate',len(cuts),'; risparmio s',round((S[b]['fine']-S[a]['inizio'])-t,1))
    json.dump(out,open('edl.json','w'))
