import json,re,difflib
from pptx import Presentation
P=Presentation("/work/mat/Lezione 19/Lezione 19 - Il costume extraeuropeo.pptx")
seg=json.load(open('/work/lez/trasc.json'))
# parole ASR
W=[]
for s in seg:
    cur=None
    for t,tok in s['parole']:
        if tok.startswith(' ') or cur is None:
            if cur: W.append(cur)
            cur=[t,tok.strip()]
        else: cur[1]+=tok
    if cur: W.append(cur)
def norm(w): return re.sub(r'[^a-z0-9àèéìòù]','',w.lower())
Wn=[norm(w[1]) for w in W]
def sentences(shape):
    out=[]
    for para in shape.text_frame.paragraphs:
        txt=''.join(r.text for r in para.runs).replace('\x0b',' ').replace('\u00a0',' ')
        txt=re.sub(r'\s+',' ',txt).strip()
        if not txt: continue
        isl=bool(re.match(r'^[-•–]\s*',txt)); txt=re.sub(r'^[-•–]\s*','',txt)
        if isl or para.level>0:
            out.append(txt); continue
        parts=re.split(r'(?<=[a-zàèéìòù0-9\)])\.\s+(?=[A-ZÀÈÉÌÒÙ])',txt)
        # ricompone abbreviazioni tipo "d.C."
        for i,p in enumerate(parts):
            p=p.strip()
            if not p: continue
            out.append(p if p[-1] in '.:;!?' else p+'.')
    return out
def fix(t):
    t=t.replace('Chao- Fu','Chao-Fu')
    t=t[0].upper()+t[1:]
    t=re.sub(r';$','.',t)
    return t
res=[]; pos=0
for i,s in enumerate(P.slides,1):
    cards=[];kw=[];pics=[]
    for sh in s.shapes:
        if sh.has_text_frame and sh.text_frame.text.strip():
            for q in sentences(sh): cards.append(fix(q))
            for para in sh.text_frame.paragraphs:
                for r in para.runs:
                    if r.font.bold and len(r.text.strip())>2: kw.append(r.text.strip())
        elif sh.shape_type==13 and sh.image.size[0]!=2000:
            pics.append(dict(l=sh.left/P.slide_width,t=sh.top/P.slide_height,w=sh.width/P.slide_width,h=sh.height/P.slide_height,size=sh.image.size,ext=sh.image.ext,idx=len(pics)))
            open(f'img_s{i}_{len(pics)-1}.{sh.image.ext}','wb').write(sh.image.blob)
    # allineamento
    for c in cards:
        words=[norm(w) for w in c.split() if norm(w)]
        if i==1: continue
        k=min(5,len(words)); head=words[:k]; best=(0,None)
        for j in range(pos,min(len(Wn)-k,pos+700)):
            r=difflib.SequenceMatcher(None,head,Wn[j:j+k]).ratio()
            if r>best[0]+1e-9: best=(r,j)
            if r>=0.99: break
        yield_=None
        res.append(dict(slide=i,testo=c,score=round(best[0],2),t=W[best[1]][0] if best[1] is not None else None,j=best[1]))
        if best[0]>=0.5 and best[1] is not None: pos=best[1]+1
    res.append(dict(slide=i,fine_slide=True,kw=kw[:12],pics=pics))
json.dump(dict(W=W,res=res),open('cards_raw.json','w'),ensure_ascii=False,indent=0)
for r in res:
    if 'testo' in r: print(r['slide'],r['t'],r['score'],r['testo'][:70])
