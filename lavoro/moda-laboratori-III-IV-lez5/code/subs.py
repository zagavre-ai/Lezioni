import sys,os,json,re
sys.path.insert(0,os.path.dirname(__file__))
from cfg import *
import assemble as AS
import bpiece as BP
FIX={'esagome':'e sagome','Esagome':'E sagome','dritto':'diritto','Dritto':'Diritto'}
def fmt(t):
    h=int(t//3600);m=int(t%3600//60);s=t%60
    return '%02d:%02d:%06.3f'%(h,m,s)
def wrap(txt,maxc=42):
    w=txt.split();lines=[];cur=''
    for x in w:
        if len(cur)+len(x)+1<=maxc or not cur: cur=(cur+' '+x).strip()
        else: lines.append(cur);cur=x
    if cur: lines.append(cur)
    return lines
def blocks_words(words):
    B=[];cur=[]
    def flush():
        nonlocal cur
        if cur: B.append((cur[0][0],cur[-1][1]+0.25,' '.join(w for _,_,w in cur)));cur=[]
    for t,te,w in words:
        m=re.match(r'^(\W*)(.*?)(\W*)$',w);w=m.group(1)+FIX.get(m.group(2),m.group(2))+m.group(3)
        if cur and cur[-1][2].lower().strip('.,;:') =='dritto' and False: pass
        txt=' '.join(x for _,_,x in cur)
        if cur and (len(wrap(txt+' '+w))>2 or t-cur[-1][1]>0.9 or t-cur[0][0]>5.5): flush()
        cur.append((t,te,w))
        if re.search(r'[.?!;:]$',w) and len(' '.join(x for _,_,x in cur))>14: flush()
    flush();return B
def make(part,od,out):
    P=AS.plan(part);info=json.load(open(od+'/info.json'))['info'];t0=0;cues=[]

    for n in P:
        L=info[n]['L']
        if n[0]=='D' and n[1:].isdigit():
            k=int(n[1:]);j=json.load(open(f'{od}/D{k}.json'));em=EMap([tuple(s) for s in j['segs']])
            a,b=BND[k-1],BND[k]
            ws=[(t0+em(w[0]),t0+em(w[1]+0.3),w[2]) for w in WORDS if a<=w[0]<b]
            cues+=blocks_words(ws)
        else:
            jf=f'{od}/{n}.json'
            if os.path.exists(jf):
                j=json.load(open(jf))
                for it in j['items']:
                    txt=(it['lab']+': ' if it['lab'] else '')+it['txt']
                    cues.append((t0+it['t'],t0+it['t']+it['d'],txt))
        hv={'COV':(f'INTRO_P{part}',1.2),'FIN':('FIN_P1' if part==1 else 'FIN1',1.2),'VER':('VER',2.6)}
        for key,(vn,ld) in hv.items():
            if n.startswith(key) and not n.startswith('FINE'):
                fv=BP.VOX+vn+'.wav'
                if os.path.exists(fv): cues.append((t0+ld,t0+ld+BP.dur(fv),BP.TXT[vn]))
        t0+=L
    cues.sort()
    with open(out,'w') as f:
        f.write('WEBVTT\n\n')
        for i,(a,b,t) in enumerate(cues):
            if i+1<len(cues): b=min(b,cues[i+1][0]-0.02)
            if b<=a: b=a+0.6
            f.write(f'{fmt(a)} --> {fmt(b)}\n'+'\n'.join(wrap(t))+'\n\n')
    return len(cues)
if __name__=='__main__':
    part=int(sys.argv[1]);print(make(part,W+f'out/P{part}',sys.argv[2]))
