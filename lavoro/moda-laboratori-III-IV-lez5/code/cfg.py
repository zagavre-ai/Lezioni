import json,os,re
W='/tmp/claude-0/s/954032300264/scratchpad/lez5/'
K='/home/user/Lezioni/kit/'
SUBJ='Laboratori tecnologici ed esercitazioni'
SUBJ_UP=SUBJ.upper()
PROF='Prof.ssa Piera Caputi'
TITLE='Industrializzazione'
TOP=['Il ciclo industriale e il campionario','La codifica dei modelli','I modelli base e le cuciture','Rimesse, orli e sagome','Diritto filo e tacche di riferimento','Fori di riferimento e dime','Collaudo del prototipo e difetti comuni','La scheda modello','La scheda tecnica del capo','Il controllo delle misure finali','Digitalizzazione e correzione digitale']
BND=[0,230.9,668.6,1029.0,1352.9,1614.6,2043.3,2310.6,2603.9,2918.5,3106.2,3537.0]
A=json.load(open(W+'b/aligned.json')); WORDS=A['words']; RES=A['res']
SIL=json.load(open(W+'b/sil.json'))
VOX='/tmp/claude-0/s/954032300264/scratchpad/voci_wt/scambio/moda-laboratori-III-IV-lez5/vox/'
def keep(a,b):
    """intervalli sorgente da tenere in [a,b]: pause tra frasi oltre 1,2 s -> 0,6 s; oltre 2,5 s ovunque -> 1 s"""
    rem=[]
    for s,e in SIL:
        if e<=a or s>=b: continue
        d=e-s
        prev=[w for w in WORDS if w[0]<s]
        end=prev[-1][2][-1:] if prev else '.'
        if d>2.5 and end not in '.?!:;': rem.append((s+0.5,e-0.5))
        elif d>1.2 and end in '.?!:;': rem.append((s+0.3,e-0.3))
    segs=[];cur=a
    for s,e in sorted(rem):
        s=max(s,a);e=min(e,b)
        if s>cur: segs.append((cur,s))
        cur=max(cur,e)
    if cur<b: segs.append((cur,b))
    return segs
class EMap:
    def __init__(s,segs):
        s.segs=segs;s.off=[];t=0
        for a,b in segs: s.off.append(t);t+=b-a
        s.total=t
    def __call__(s,x):
        for (a,b),o in zip(s.segs,s.off):
            if a<=x<=b: return o+x-a
            if x<a: return o   # in una pausa tagliata
        return s.total
