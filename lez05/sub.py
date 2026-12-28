import sys,os,json,re,difflib
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from core import *
import vox,prof
from prof import src2out
TXT={v['nome']:v['testo'] for v in json.load(open(SC+'wt_voci/scambio/alb-alimentazione-III-IV-lez05/testi_voci.json'))}
segs=json.load(open(W+'trasc.json'))
tw=[]
for s in segs:
    cur=None
    for t,w in s['parole']:
        if w.startswith(' ') or cur is None:
            if cur: tw.append(cur)
            cur=[t,w.strip()]
        else: cur[1]+=w
    if cur: tw.append(cur)
pdf=open(W+'pdf.txt').read()
VOC={}
for w in re.findall(r"[A-Za-zÀ-ÿ'’-]{5,}",pdf): VOC.setdefault(w.lower(),w)
FIX={'seurop':'SEUROP','anisakis':'Anisakis','salmonella':'Salmonella','würstel':'würstel','iarc':'IARC','fao':'FAO','sarcomero':'sarcomero','mioglobina':'mioglobina'}
def fix(w):
    m=re.match(r"^([^\wÀ-ÿ]*)(.*?)([^\wÀ-ÿ]*)$",w); a,c,b=m.groups(); l=c.lower()
    if l in FIX: return a+FIX[l]+b
    if len(l)>=6 and l not in VOC:
        r=[x for x in difflib.get_close_matches(l,list(VOC),3,0.92) if x[0]==l[0] and abs(len(x)-len(l))<=1][:1]
        if r:
            n=VOC[r[0]]; c=n if not c[:1].isupper() else n[:1].upper()+n[1:]
    return a+c+b
def cues(words):
    """words=[(t,text)] -> [(a,b,text)] max 2 righe x 42"""
    out=[];cur=[]
    def flush(end):
        if not cur: return
        txt=' '.join(w for _,w in cur); a=cur[0][0]
        L=[];line=''
        for w in txt.split():
            if len(line)+len(w)+1>42 and line: L.append(line);line=w
            else: line=(line+' '+w).strip()
        L.append(line)
        out.append([a,end,'\n'.join(L)])
    for i,(t,w) in enumerate(words):
        cur.append((t,w))
        txt=' '.join(x for _,x in cur)
        nxt=words[i+1][0] if i+1<len(words) else t+1.0
        brk=(re.search(r'[.?!]$',w) and len(txt)>25) or len(txt)>64 or (re.search(r'[,;:]$',w) and len(txt)>55) or nxt-t>0.9
        if brk and len(txt)>0:
            flush(min(nxt-0.05,t+0.9)); cur.clear()
    flush(words[-1][0]+1.0 if words else 0)
    # durata 1-6 s, nessuna sovrapposizione
    for k in range(len(out)):
        a,b,x=out[k]
        if k+1<len(out): b=min(b,out[k+1][0]-0.04)
        out[k][1]=max(b,a+0.8)
        if k+1<len(out): out[k][1]=min(out[k][1],out[k+1][0]-0.02)
    return out
def voice_words(name,v0,piece_start):
    vw,vd=vox.prep_voice(name,vox_dir); A=vox.words_of(vw)  # [(t,w)]
    K=TXT[name].split()
    na=[re.sub(r'\W','',x[1].lower()) for x in A]; nk=[re.sub(r'\W','',x.lower()) for x in K]
    sm=difflib.SequenceMatcher(None,nk,na,autojunk=False); tm=[None]*len(K)
    for b in sm.get_matching_blocks():
        for i in range(b.size): tm[b.a+i]=A[b.b+i][0]
    # interpolazione
    last=0.0
    for i in range(len(K)):
        if tm[i] is None:
            j=i
            while j<len(K) and tm[j] is None: j+=1
            nxt=tm[j] if j<len(K) else vd
            n=j-i
            for q in range(n): tm[i+q]=last+(nxt-last)*(q+1)/(n+1) if False else last+(nxt-last)*(q)/(n+1)
        last=tm[i]
    return [(piece_start+v0+tm[i],K[i]) for i in range(len(K))]
vox_dir=SC+'vox'
V0={'AP':0.9,'M':0.8,'COP':1.0}
VOICE={'COP':'A0_BENVENUTO','AP1_1':'A1_APPROF_1','AP1_2':'A1_APPROF_2','AP2_1':'A2_APPROF_1','AP2_2':'A2_APPROF_2','AP3_1':'A3_APPROF_1','AP3_2':'A3_APPROF_2','AP3_3':'A3_APPROF_3','AP4_1':'A4_APPROF_1','AP4_2':'A4_APPROF_2','AP5_1':'A5_APPROF_1','AP5_2':'A5_APPROF_2','AP6_1':'A6_APPROF_1','AP6_2':'A6_APPROF_2',
 'PIL1':'A1_PILLOLA_CARNE','PIL2':'A2_PILLOLA_CLASSIFICAZIONE','PIL3':'A3_PILLOLA_CONSERVAZIONE','PIL4':'A4_PILLOLA_NUTRIZIONE','PIL5':'A5_PILLOLA_ITTICI','PIL6':'A6_PILLOLA_MOLLUSCHI',
 'M1':'MAPPA_1','M2':'MAPPA_2','M3':'MAPPA_3','M4':'MAPPA_4','M5':'MAPPA_5','GLOSS':'Z1_GLOSSARIO','RIP':'Z2_RIPASSO_FINALE','SPIEGONE':'Z4_SPIEGONE_PARTE2','COMPITI':'Z3_COMPITI'}
def v0of(k):
    if k.startswith('AP'): return 0.9
    if re.match(r'M\d',k): return 0.8
    if k=='COP': return 1.0
    return 3.0 if k not in ('COMPITI',) else 3.0
def run(part):
    tl=json.load(open(OUT+'Part%d_timeline_raw.json'%part))
    allw=[]
    for k,st,du in tl:
        if k.startswith('P_D'):
            ch=k[2:]; e=prof.edl[ch]; iv=e['iv']
            seg=[(st+src2out(iv,t),fix(w)) for t,w in tw if e['t0']-0.01<=t<=e['t1'] and re.sub(r'\W','',w.lower()) not in ('ehm','um','uhm','eh','uh','mh','hm','mhm','ehh','umm') and not re.fullmatch(r'[EeÉé],',w)]
            allw+=seg
        elif k in VOICE:
            allw+=voice_words(VOICE[k],v0of(k),st)
    allw.sort(key=lambda x:x[0])
    return allw
def vtt(words,path):
    C=cues(words)
    def f(t): return '%02d:%02d:%06.3f'%(int(t//3600),int(t%3600//60),t%60)
    with open(path,'w') as o:
        o.write('WEBVTT\n\n')
        for i,(a,b,x) in enumerate(C,1): o.write('%d\n%s --> %s\n%s\n\n'%(i,f(a),f(b),x))
    return len(C)
if __name__=='__main__':
    p=int(sys.argv[1]); w=run(p); print(len(w),'parole', vtt(w,OUT+'Scienza_alimentazione_Lez5_Parte%d_1080p.vtt'%p))
