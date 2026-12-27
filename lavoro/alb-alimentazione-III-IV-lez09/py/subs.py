# -*- coding: utf-8 -*-
# Sottotitoli (.vtt) sul montaggio finale: voce della prof (trascrizione, termini corretti col materiale) + voci Kore (testi).
import sys,os,json,re,difflib
sys.path.insert(0,'/tmp/claude-0/s/518906046507/scratchpad/lav/py')
from lib import *
import plan as P, voci as VO, kore as Kr
OUT=f'{LAV}/out'; ASM=f'{LAV}/asm'
def ts(t):
    t=max(t,0); h=int(t//3600); m=int(t%3600//60); s=t%60
    return f'{h:02d}:{m:02d}:{s:06.3f}'
def vocab():
    w=set()
    for u in P.U:
        for x in re.findall(r"[A-Za-zÀ-ÿ’']{4,}",u['t'] or ''): w.add(x)
    for t in VO.V.values():
        for x in re.findall(r"[A-Za-zÀ-ÿ’']{4,}",t): w.add(x)
    return w
VOC=vocab(); LOW={}
for x in VOC: LOW.setdefault(x.lower(),x)
def fix(txt):
    def rep(m):
        w=m.group(0)
        if len(w)<5 or w.lower() in LOW: return w
        c=difflib.get_close_matches(w.lower(),list(LOW),1,0.86)
        if c:
            r=LOW[c[0]]
            return r if not w[0].isupper() else r[0].upper()+r[1:]
        return w
    return re.sub(r"[A-Za-zÀ-ÿ]+",rep,txt)
def chunks(txt,maxc=84):
    ws=txt.split(); out=[];cur=''
    for w in ws:
        if len(cur)+len(w)+1>maxc and cur: out.append(cur); cur=w
        else: cur=(cur+' '+w).strip()
    if cur: out.append(cur)
    return out
def wrap(t):
    if len(t)<=42: return t
    ws=t.split(); best=None
    for i in range(1,len(ws)):
        a=' '.join(ws[:i]); b=' '.join(ws[i:])
        sc=max(len(a),len(b))
        if best is None or sc<best[0]: best=(sc,a,b)
    return best[1]+'\n'+best[2]
def cues_for(t0,t1,text):
    ch=[c for sn in re.split(r'(?<=[.?!])\s+',text) for c in chunks(sn)]; tot=sum(len(c) for c in ch) or 1; out=[]; t=t0
    for c in ch:
        d=(t1-t0)*len(c)/tot; out.append((t,t+d,c)); t+=d
    return out
def main(part,outp):
    TL=json.load(open(f'{ASM}/timeline_full_Parte{part}.json')); tr=json.load(open(f'{LAV}/trasc.json'))
    plan,_=P.assign(); pl={p['name']:p for p in plan}
    cues=[]
    for code,start,d,name in TL:
        if name in pl and pl[name]['kind']=='PROF':
            p=pl[name]; ks=p['keep']; a,b=p['seg']
            for sg in tr[a:b]:
                t0=start+1.0+P.out_time(ks,sg['inizio']); t1=start+1.0+P.out_time(ks,sg['fine'])
                txt=fix(sg['testo'].strip())
                if txt and t1>t0+0.2: cues+=cues_for(t0,t1,txt)
        else:
            f=f'{OUT}/{name}.json'
            if not os.path.exists(f): continue
            J=json.load(open(f))
            if False and 'sent' in J:
                ss=Kr.sents(VO.V[J['vname']]); st=J['sent']; vo=J.get('voff',1.0); L=J.get('L',0)
                disp=Kr.sents(VO.V[J['vname']])
                for i,s in enumerate(ss):
                    t0=start+vo+st[i]; t1=start+vo+(st[i+1] if i+1<len(st) else L)
                    cues+=cues_for(t0,t1-0.05,s)
    cues.sort()
    # niente sovrapposizioni
    res=[]
    for i,(a,b,c) in enumerate(cues):
        if i+1<len(cues): b=min(b,cues[i+1][0]-0.02)
        if b>a+0.15: res.append((a,b,c))
    with open(outp,'w') as f:
        f.write('WEBVTT\n\n')
        for k,(a,b,c) in enumerate(res,1): f.write(f'{k}\n{ts(a)} --> {ts(b)}\n{wrap(c)}\n\n')
    print(outp,len(res),'cue')
if __name__=='__main__': main(int(sys.argv[1]),sys.argv[2])
