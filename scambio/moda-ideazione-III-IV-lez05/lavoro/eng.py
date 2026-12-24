import json,re,unicodedata,difflib,subprocess,os,html,sys
from playwright.sync_api import sync_playwright
sys.path.insert(0,'/home/user/w/pr2')
from data import *
VOX='/home/user/Lezioni/scambio/moda-ideazione-III-IV-lez05/vox/'
SND='/home/user/Lezioni/kit/suoni/'
VT='/home/user/w/vt/'
OUT='/home/user/w/sc/'; os.makedirs(OUT,exist_ok=True)
TEXTS={x['nome']:x['testo'] for x in json.load(open('/home/user/Lezioni/scambio/moda-ideazione-III-IV-lez05/testi_voci.json'))}
def dur(n): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',VOX+n+'.wav'],capture_output=True,text=True).stdout)
def norm(w):
    w=unicodedata.normalize('NFD',w.lower());w=''.join(c for c in w if unicodedata.category(c)!='Mn');return re.sub(r'[^a-z0-9]','',w)
_cache={}
def clock(name):
    """ritorna f(offset_carattere)->secondi, allineando il testo sorgente con la trascrizione della voce"""
    if name in _cache:return _cache[name]
    txt=TEXTS[name]; D=dur(name)
    seg=json.load(open(VT+name+'.json')); A=[]
    for s in seg:
        cur=None
        for t,p in s['parole']:
            if p.startswith(' ') or cur is None:
                if cur:A.append(cur)
                cur=[p.strip(),t]
            else: cur[0]+=p
        if cur:A.append(cur)
    A=[a for a in A if norm(a[0])]
    S=[(m.group(),m.start()) for m in re.finditer(r'\S+',txt)]; S=[(w,o) for w,o in S if norm(w)]
    sm=difflib.SequenceMatcher(None,[norm(a[0]) for a in A],[norm(w) for w,o in S],autojunk=False)
    pts={}
    for b in sm.get_matching_blocks():
        for k in range(b.size): pts[S[b.b+k][1]]=A[b.a+k][1]
    xs=sorted(pts); 
    def f(off):
        import bisect
        if not xs:return D*off/len(txt)
        i=bisect.bisect_right(xs,off)-1
        if i<0:
            return max(0,pts[xs[0]]*off/max(1,xs[0]))
        if i+1>=len(xs):
            a=xs[i];return pts[a]+(D-pts[a])*(off-a)/max(1,len(txt)-a)*0.9
        a,b=xs[i],xs[i+1]
        return pts[a]+(pts[xs[i+1]]-pts[a])*(off-a)/max(1,b-a)
    _cache[name]=(f,D,len(pts)/max(1,len(S)));return _cache[name]
def times(name,keys,start=0):
    f,D,cov=clock(name); txt=TEXTS[name]; cur=start; out=[]
    for k in keys:
        if k is None: out.append(f(cur)); continue
        i=txt.find(k,cur)
        if i<0: raise SystemExit(f'chiave non trovata {name}: {k}')
        out.append(f(i)); cur=i+len(k)
    return out
