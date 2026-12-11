import json,re,difflib,sys
pdf=open('../pdf.txt').read().split('\n=====PAG\n')
t=json.load(open('trasc.json'))
W=[]  # (time,word_norm,seg_idx)
def norm(s):
    s=s.lower(); s=re.sub(r"[^a-zàèéìòù0-9]+","",s); return s[:4]
for si,s in enumerate(t):
    cur=''
    ws=s['parole']
    # merge subword tokens: tokens starting with space start a word
    words=[]
    for tt,p in ws:
        if p.startswith(' ') or not words: words.append([tt,p.strip()])
        else: words[-1][1]+=p
    for tt,p in words:
        n=norm(p)
        if n: W.append((tt,n,si))
# PDF blocks
blocks=[]  # (page, text, kind)
for pi,pg in enumerate(pdf):
    lines=[l.strip() for l in pg.split('\n') if l.strip()]
    if pi==0: continue
    # join lines to paragraphs: list items begin with '- '
    items=[];cur=''
    for l in lines:
        if l.startswith('- '):
            if cur: items.append(cur)
            cur=l
        else: cur=(cur+' '+l).strip()
    if cur: items.append(cur)
    # split non-list into sentences unless list; handle list group
    txt=' '.join(items)
    blocks.append((pi+1,items))
# produce sentence units: sentences from prose; list = intro sentence + bullets as one unit
units=[]
carry=''
for pg,items in blocks:
    for it in items:
        pass
# simpler: concatenate whole doc as stream of items with page tags
stream=[]
for pg,items in blocks:
    for it in items: stream.append((pg,it))
# sentence split
sent_re=re.compile(r'(?<=[.!?:;])\s+(?=[A-ZÀÈÉÌÒÙ0-9"«“])')
units=[]; 
i=0
buf=None
for pg,it in stream:
    if it.startswith('- '):
        if buf and buf['list']: buf['text'].append(it)
        else:
            # attach to previous sentence unit if it ended with ':'
            if units and units[-1]['text'].rstrip().endswith(':') and not units[-1]['list']:
                u=units.pop(); u['list']=True; u['text']=[u['text'],it]; buf=u; units.append(u)
            else:
                buf={'page':pg,'list':True,'text':[it]}; units.append(buf)
        continue
    buf=None
    for s in sent_re.split(it):
        if s.strip(): units.append({'page':pg,'list':False,'text':s.strip()})
# normalise list unit text
for u in units:
    u['full']=u['text'] if isinstance(u['text'],str) else '\n'.join(u['text'])
    u['words']=[norm(w) for w in re.split(r'\s+',u['full'].replace('\n',' ')) if norm(w)]
json.dump([ {k:u[k] for k in ('page','list','full')} for u in units],open('units.json','w'),ensure_ascii=False)
print(len(units),sum(len(u['words']) for u in units))
# alignment
A=[n for u in units for n in u['words']]
owner=[i for i,u in enumerate(units) for _ in u['words']]
B=[w[1] for w in W]
sm=difflib.SequenceMatcher(None,A,B,autojunk=False)
tm=[None]*len(A)
for a,b,n in sm.get_matching_blocks():
    for k in range(n): tm[a+k]=b+k
print('matched',sum(x is not None for x in tm),len(A))
out=[]
for ui,u in enumerate(units):
    idx=[tm[j] for j in range(len(A)) if owner[j]==ui and tm[j] is not None]
    n=len(u['words'])
    if len(idx)>=max(2,0.3*n): out.append((ui,W[min(idx)][0],W[max(idx)][0],len(idx)/n))
    else: out.append((ui,None,None,len(idx)/n if n else 0))
json.dump({'W':[(a,b,c) for a,b,c in W],'units':[[o[0],o[1],o[2],round(o[3],2)] for o in out]},open('al.json','w'))
print('unaligned',sum(1 for o in out if o[1] is None))
