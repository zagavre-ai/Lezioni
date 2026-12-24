# -*- coding: utf-8 -*-
import json,re
P=json.load(open('/work/lez17/slide_par.json'))
def build():
    # unisce i paragrafi spezzati fra slide
    paras=[]
    for i,o in enumerate(P):
        if o['slide']==1: continue
        paras.append(dict(slide=o['slide'],runs=[list(r) for r in o['runs']]))
    out=[]; cur=None
    for p in paras:
        t=''.join(r[0] for r in p['runs']).strip()
        if cur is not None:
            ct=''.join(r[0] for r in cur['runs']).strip()
            if ct[-1] not in '.:;?!,' and not cur.get('lista'):
                cur['runs']+= [[' ',False]]+p['runs']; continue
            out.append(cur)
        cur=dict(slide=p['slide'],runs=p['runs'])
        cur['lista']= t[-1] in ';' or (t[:1].islower() and len(t)<120)
    out.append(cur); return out
def split_sent(runs):
    # divide in frasi su ". " seguito da maiuscola, mantenendo i grassetti
    full=''.join(r[0] for r in runs)
    cuts=[m.end() for m in re.finditer(r'[.?!]\s+(?=[A-ZÀ-Ü«“"L])',full)]
    bounds=[0]+cuts+[len(full)]
    res=[]; pos=0
    for a,b in zip(bounds[:-1],bounds[1:]):
        seg=[]; 
        for t,bd in runs:
            s=pos; e=pos+len(t); pos=e
            lo=max(a,s); hi=min(b,e)
            if lo<hi: seg.append([t[lo-s:hi-s],bd])
        pos=0; 
        res.append(seg)
    # ricalcolo posizione run per ogni segmento (pos reset)
    return res
def units():
    U=[]
    for p in build():
        runs=p['runs']; full=''.join(r[0] for r in runs)
        cuts=[m.end() for m in re.finditer(r'[.?!]\s+(?=[A-ZÀ-Ü«“"])',full)]
        bounds=[0]+cuts+[len(full)]
        for a,b in zip(bounds[:-1],bounds[1:]):
            seg=[];pos=0
            for t,bd in runs:
                s=pos;e=pos+len(t);pos=e
                lo=max(a,s);hi=min(b,e)
                if lo<hi: seg.append([t[lo-s:hi-s],bd])
            txt=''.join(x[0] for x in seg).strip()
            if txt: U.append(dict(slide=p['slide'],runs=seg,text=txt))
    return U
if __name__=='__main__':
    U=units(); print(len(U))
    for u in U: print(u['slide'],len(u['text']),u['text'][:70])
