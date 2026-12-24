import sys,json,re,bisect
sys.path.insert(0,'/home/user/w/pr2')
from eng import *
EDL=json.load(open('/home/user/w/pr/edl.json'));SEG=json.load(open('/home/user/w/trasc.json'))
FIX={'inmation':'himation','imation':'himation','kitone':'chitone','xomide':'exomide','fibola':'fibula','giavollotti':'giavellotti','garaggiavano':'gareggiavano','bratelle':'bretelle','rattangolare':'rettangolare','crepis':'krepis','elenistico':'ellenistico','elennisti':'ellenistico','peplodorico':'peplo dorico','chlamide':'clamide','klena':'klaina','periodoelenistico':'periodo ellenistico','cirpassi':'ciprie','cipre':'ciprie','belletti':'belletti','tribon':'tribon','egkiklion':'egkyklion','strofio':'strofio','coturni':'coturni','pelo':'pelo','sakkos':'sakkos','saccos':'sakkos','poderes':'poderes','faino':'phainomerides','merides':'phainomerides'}
def fixw(w):
    k=re.sub(r'[^a-zà-ú]','',w.lower())
    if k in FIX:
        r=FIX[k];return (r.capitalize() if w[:1].isupper() else r)+re.sub(r'^[A-Za-zà-ú]+','',w)
    return w
def ts(s):
    h,r=divmod(s,3600);m,r=divmod(r,60);return '%02d:%02d:%06.3f'%(h,m,r)
def cues(words,t_end):
    """words: [(t,parola)] -> cue (a,b,testo)"""
    out=[];cur=[];
    def flush(endt):
        if not cur:return
        txt=' '.join(w for _,w in cur);a=cur[0][0]
        # due righe max 42
        parts=txt.split(' ');l1='';l2=''
        for p in parts:
            if len(l1)+len(p)+1<=42 and not l2:l1=(l1+' '+p).strip()
            else:l2=(l2+' '+p).strip()
        out.append((a,max(a+0.8,min(endt,a+6.5)),l1+('\n'+l2 if l2 else '')))
    for i,(t,w) in enumerate(words):
        if cur and (sum(len(x)+1 for _,x in cur)+len(w)>78 or t-cur[0][0]>5.5):
            flush(t-0.05);cur=[]
        cur.append((t,w))
        if w.endswith(('.','?','!')) and sum(len(x)+1 for _,x in cur)>28:
            nt=words[i+1][0] if i+1<len(words) else t_end
            flush(min(nt-0.05,t+3));cur=[]
    flush(t_end)
    return out
def prof_words(n):
    T=EDL[n-1];a,b=T['segs'];W=[]
    for s in SEG[a:b+1]:
        cur=None
        for t,p in s['parole']:
            if p.startswith(' ') or cur is None:
                if cur:W.append(cur)
                cur=[t,p.strip()]
            else:cur[1]+=p
        if cur:W.append(cur)
    # tempo sorgente -> tempo del pezzo
    def mp(t):
        for x,y,o in T['M']:
            if t<=y:return o+max(0,t-x)
        return T['dur']
    return [(mp(t),fixw(w)) for t,w in W if w.strip()],T['dur']
VOFF={'COV':1.0,'A':0.8,'M':0.8,'R':1.6,'GL':1.6,'RF':1.6,'SP':1.6,'VER':1.4,'C':0.8}
def kore_words(name,off):
    f,D,_=clock(name);txt=TEXTS[name]
    return [(off+f(m.start()),m.group()) for m in re.finditer(r'\S+',txt)],off+D
def vtt(tl,outp):
    allc=[]
    for name,st,d in tl:
        w=None
        if name.startswith('D') and name[1:].isdigit():
            w,te=prof_words(int(name[1:]))
        elif name=='cover':w,te=kore_words('BENVENUTO',1.0)
        elif name[0]=='A' and name[1:].isdigit():w,te=kore_words(f'A{name[1:]}_APPROF',0.8)
        elif name[0]=='M' and name[1:].isdigit():w,te=kore_words(f'A{name[1:]}_MAPPA',0.8)
        elif name[0]=='R' and name[1:].isdigit():w,te=kore_words(f'A{name[1:]}_RIPASSO',1.6)
        elif name=='GL':w,te=kore_words('GLOSSARIO',1.6)
        elif name=='RF':w,te=kore_words('RIPASSO_FINALE',1.6)
        elif name=='spieg':w,te=kore_words('SPIEGONE',1.6)
        elif name=='VER':w,te=kore_words('VERIFICA',1.4)
        elif name=='C':w,te=kore_words('COMPITI',0.8)
        if not w:continue
        for a,b,t in cues(w,te):allc.append((st+a,st+min(b,d),t))
    with open(outp,'w') as f:
        f.write('WEBVTT\n\n')
        for i,(a,b,t) in enumerate(allc):f.write(f'{ts(a)} --> {ts(b)}\n{t}\n\n')
    print(outp,len(allc))
if __name__=='__main__':
    vtt(json.load(open(sys.argv[1])),sys.argv[2])
