# Piano dei tagli del docente: intervalli di sorgente per pezzo, pause accorciate, fillers tolti.
import json,re,sys
W='/tmp/claude-0/s/191182606196/scratchpad/w/'
segs=json.load(open(W+'trasc.json'))
sil=[tuple(map(float,l.split())) for l in open(W+'sil.txt') if l.strip()]
FILL=re.compile(r"^(the |eh |um |ehm |uh |è )*(um|eh|ehm|uh|è|the um|eh um)[\.\,\!\?]*$",re.I)
# confini dei pezzi: (nome, inizio frase che apre il pezzo)
B=[('D0',0.0),('D1a',168.4),('D1b',394.76),('D2a',645.54),('D2b',997.61),('D3a',1363.08),('D3b',1626.98),('D3c',2100.52),
   ('D4a',2391.56),('D4b',2620.68),('D5a',2853.96),('D5b',3189.89),('D6a',3422.09),('D6b',3769.16),('FINE',3896.0)]
DROP=[(3766.0,3768.2)]
def isfill(s): return FILL.match(s['testo'].strip()) and s['fine']-s['inizio']<1.8
def chunk(i):
    n,a=B[i]; b=B[i+1][1]
    S=[s for s in segs if s['inizio']>=a-0.05 and s['inizio']<b-0.05 and not any(x-0.05<=s['inizio']<=y for x,y in DROP)]
    sp=[s for s in S if not isfill(s)]
    t0=max(sp[0]['inizio']-0.05,0); t1=sp[-1]['fine']
    # silenzi interni (unisco quelli adiacenti ai filler)
    inner=[(s,e) for s,e in sil if s>=t0-0.01 and e<=t1+0.01]
    # parole: blocchi parlati = complemento dei silenzi, tolti i filler
    fill=[(s['inizio']-0.05,s['fine']+0.05) for s in S if isfill(s) and t0<s['inizio']<t1]
    cuts=sorted(inner+fill)
    m=[]
    for s,e in cuts:
        if m and s<=m[-1][1]+0.02: m[-1]=(m[-1][0],max(m[-1][1],e))
        else: m.append((s,e))
    def sent_end(t): # l'ultimo segmento non filler che finisce prima di t chiude una frase?
        p=[x for x in sp if x['fine']<=t+0.1]
        return bool(p) and p[-1]['testo'].strip()[-1:] in '.?!'
    iv=[];cur=t0;pa=[]
    for s,e in m:
        L=e-s
        if L>=0.5:
            fra=sent_end(s)
            keep=L
            if fra and L>1.2: keep=0.6
            elif L>2.5: keep=1.0
            if keep<L-0.01:
                head,tail=keep*0.75,keep*0.25
                iv.append((cur,s+head)); cur=e-tail; pa.append((round(s,2),round(L,2),keep))
    iv.append((cur,t1+0.0))
    return n,a,b,t0,t1,iv,pa
if __name__=='__main__':
    out={}
    for i in range(len(B)-1):
        n,a,b,t0,t1,iv,pa=chunk(i)
        d=sum(y-x for x,y in iv)
        out[n]={'a':a,'b':b,'t0':t0,'t1':t1,'iv':iv,'dur':d,'pause':pa}
        print(n,'%.1f-%.1f'%(t0,t1),'durata %.1f'%d,'risparmio %.1f'%((t1-t0)-d),'pause',len(pa),'ultime parole:',[s['testo'] for s in segs if s['fine']<=t1+0.05 and not isfill(s)][-1][-60:])
    json.dump(out,open('edl.json','w'),indent=1)
    print('tot',sum(v['dur'] for v in out.values())/60)
