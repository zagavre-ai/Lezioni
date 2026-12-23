import sys,json,re
sys.path.insert(0,'/tmp/claude-0/s/859877325679/scratchpad/w')
import plan,kore,voci
W='/tmp/claude-0/s/859877325679/scratchpad/w/'
asr=json.load(open('/tmp/claude-0/s/859877325679/scratchpad/lez/trasc.json'));P=json.load(open(W+'piano.json'))['pezzi']
FIXW=[(r'\bcoccarda\b','coccarda'),(r'\bfioremente\b','fieramente'),(r'\bwatto\b','Watteau'),(r'\bLady Nill\b','Lady Nill'),(r'\brococo\b','rococò'),(r'\bRococo\b','Rococò')]
def words():
    out=[]
    for s in asr:
        toks=s['parole'];cur=None
        for i,(t,w) in enumerate(toks):
            nxt=toks[i+1][0] if i+1<len(toks) else s['fine']
            if w.startswith(' ') or cur is None:
                if cur: out.append(cur)
                cur=[t,nxt,w.strip()]
            else: cur[2]+=w;cur[1]=nxt
        if cur: out.append(cur)
    return out
WD=words()
def prof_cues(i):
    p=P[i];cues=[]
    ws=[]
    for x,y,cum in p['map']:
        for t0,t1,w in WD:
            if t0>=x-0.02 and t0<y: ws.append((cum+(t0-x)-p['a'],cum+(min(t1,y)-x)-p['a'],w))
    ws.sort()
    cur=[]
    def flush():
        if cur:
            txt=' '.join(c[2] for c in cur)
            for a,b in FIXW: txt=re.sub(a,b,txt)
            cues.append([cur[0][0],cur[-1][1]+0.1,txt])
    for k,w in enumerate(ws):
        cur.append(w);txt=' '.join(c[2] for c in cur);d=cur[-1][1]-cur[0][0]
        gap=(ws[k+1][0]-w[1]) if k+1<len(ws) else 9
        end=w[2][-1:] in '.?!'
        if len(txt)>=76 or d>5.5 or (end and len(txt)>=30) or (gap>0.9 and len(txt)>=20) or (w[2][-1:] in ',;:' and len(txt)>=60):
            flush();cur=[]
    flush()
    for a,b in zip(cues,cues[1:]):
        if a[1]>b[0]: a[1]=b[0]-0.02
    return cues
def wrap(t):
    if len(t)<=42: return t
    m=len(t)//2;sp=[i for i,c in enumerate(t) if c==' '];k=min(sp,key=lambda i:abs(i-m));return t[:k]+'\n'+t[k+1:]
def vt(s):
    h=int(s//3600);m=int(s%3600//60);return '%02d:%02d:%06.3f'%(h,m,s%60)
LEAD={'P1_BENVENUTO':1.0,'C_COMPITI':1.0}
def vname(e):
    t=e[0]
    return {'cover':'P1_BENVENUTO','S':'S_SPIEGONE','G':'G_GLOSSARIO','RF':'RF_RIPASSO','MF':'MF_MAPPA','C':'C_COMPITI'}.get(t) or ('R%d_PILLOLA'%e[1] if t=='R' else 'M%d_MAPPA'%e[1] if t=='M' else e[1] if t=='A' else None)
def main(part,out):
    seq=plan.P1 if part==1 else plan.P2;TL=json.load(open(W+'timeline_Parte%d.json'%part));assert len(seq)==len(TL)
    cues=[]
    for e,(n,t0,d) in zip(seq,TL):
        if e[0]=='P':
            for a,b,x in prof_cues(e[1]): cues.append((t0+a,t0+b,x))
        else:
            vn=vname(e)
            if not vn: continue
            S=kore.split_sents(voci.V[vn]);tm,dv=kore.align(vn,voci.V[vn]);lead=LEAD.get(vn,1.2)
            for s,(a,b) in zip(S,tm): cues.append((t0+lead+a,t0+lead+b,s))
    def chunks(x):
        if len(x)<=80: return [x]
        w=x.split();res=[];cur=''
        for t in w:
            if len(cur)+len(t)+1>78 or (cur and len(cur)>45 and cur[-1] in ',;:'): res.append(cur);cur=t
            else: cur=(cur+' '+t).strip()
        if cur: res.append(cur)
        return res
    with open(out,'w') as f:
        f.write('WEBVTT\n\n')
        for a,b,x in cues:
            ch=chunks(x);tot=sum(len(c) for c in ch);t=a
            for c in ch:
                l=(b-a)*len(c)/tot;f.write('%s --> %s\n%s\n\n'%(vt(t),vt(t+l-0.02),wrap(c)));t+=l
    print(out,len(cues),'cue')
if __name__=='__main__':
    main(int(sys.argv[1]),sys.argv[2])
