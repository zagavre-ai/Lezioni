import json,re,sys,difflib,unicodedata
sys.path.insert(0,'.')
from common import W
cuts=json.load(open(W+'/cuts.json'))
def tmap(k,t):
    acc=0
    for a,b in cuts[k]:
        if t<a: return acc
        if t<=b: return acc+t-a
        acc+=b-a
    return acc
d=json.load(open(W+'/trasc.json'))
pdf=open(W+'/pdf_marked.txt').read().replace('⟦','').replace('⟧','')
vocab=set(re.findall(r"[A-Za-zÀ-ÿ'’-]{5,}",pdf)); vl={v.lower():v for v in vocab}
# parole comuni italiane da non toccare: quelle gia' presenti nel PDF
def corr(w):
    m=re.match(r"^([^\wÀ-ÿ]*)(.*?)([^\wÀ-ÿ]*)$",w); pre,core,post=m.groups()
    if len(core)<5 or core.lower() in vl: return w
    c=difflib.get_close_matches(core.lower(),list(vl),n=1,cutoff=0.84)
    if c:
        r=vl[c[0]]
        if core[0].isupper() and not r[0].isupper(): r=r[0].upper()+r[1:]
        return pre+r+post
    return w
TERMS={'Murix':'Murex','Brandaris':'brandaris','Trunculus':'trunculus','Ericeus':'erinaceus','shelmes':'chermes','Shelmes':'Chermes','Cermes':'Chermes','Berkin':'Perkin','tittoriale':'tintoriale','tittoriali':'tintoriali','inobilitazione':'nobilitazione','Inobilitazione':'Nobilitazione','florescenti':'fluorescenti','florceina':'fluoresceina','radomina':'rodamina','Cromfori':'cromofori','cromfori':'cromofori','Liberman':'Liebermann','Shift':'Schiff','tracetato':'triacetato','Tracetato':'triacetato','poliessere':'poliestere','poliemmidi':'poliammidi','pollimide':'poliammidi','Pollimide':'Poliammidi','tolene':'toluene','naftalene':'naftalene','tricomia':'tricromia','Tricomia':'Tricromia','Cia':'C.I.E.','Young':'Young'}
out={}
for k,v in cuts.items():
    s=v[0][0]; e=v[-1][1]; cues=[]
    for seg in d:
        if seg['fine']<s or seg['inizio']>e: continue
        W_=[];cur=None
        for t,p in seg['parole']:
            if p.startswith(' ') or cur is None:
                if cur: W_.append(cur)
                cur=[t,p.strip()]
            else: cur[1]+=p
        if cur: W_.append(cur)
        W_=[(t,w.replace('<unk>','°')) for t,w in W_ if s-0.05<=t<=e]
        W_=[(t,TERMS.get(w.strip('.,;:?'),w.strip('.,;:?')).join(['',''])+ (w[len(w.rstrip('.,;:?')):]) if w.strip('.,;:?') in TERMS else corr(w)) for t,w in W_]
        # blocchi da max 2 righe x 42 caratteri (~84), spezzati su punteggiatura
        blk=[];cw=[]
        for t,w in W_:
            cw.append((t,w))
            txt=' '.join(x for _,x in cw)
            if (len(txt)>70 and w[-1] in ',;') or len(txt)>84 or w[-1] in '.?!':
                blk.append(cw);cw=[]
        if cw: blk.append(cw)
        for b in blk:
            if not b: continue
            txt=' '.join(x for _,x in b); t0=tmap(k,b[0][0]); t1=tmap(k,b[-1][0])+0.5
            # due righe
            if len(txt)>42:
                words=txt.split();l1='';i=0
                while i<len(words) and len(l1+' '+words[i])<=42: l1=(l1+' '+words[i]).strip();i+=1
                txt=l1+'\n'+' '.join(words[i:])
            cues.append([round(t0,2),round(t1,2),txt])
    for i in range(len(cues)-1):
        if cues[i][1]>cues[i+1][0]-0.02: cues[i][1]=cues[i+1][0]-0.02
    out[k]=cues
json.dump(out,open(W+'/cues_prof.json','w'),ensure_ascii=False)
print({k:len(v) for k,v in out.items()}); print(out['A3'][5:9])
