import json,re
paras=json.load(open('paras.json'))
chars=[]  # (ch,bold,slide)
prev_end=''
for si,runs in paras:
    txt=''.join(t for t,_ in runs)
    if chars:
        last=''.join(c for c,_,_ in chars[-3:])
        # join if previous paragraph doesn't end a sentence/bullet
        if last.rstrip()[-1:] in '.:;': chars.append(('\n',False,si))
        else: chars.append((' ',False,si))
    for t,b in runs:
        for c in t: chars.append((c,b,si))
s=''.join(c for c,_,_ in chars)
# split
cuts=[0]
for m in re.finditer(r'(?<=[.;:])(?:\s*\n\s*|\s+(?=[A-ZÀ-Ù]))',s):
    cuts.append(m.end())
cuts.append(len(s))
sents=[]
for a,b in zip(cuts,cuts[1:]):
    seg=chars[a:b]
    while seg and seg[-1][0] in ' \n': seg=seg[:-1]
    while seg and seg[0][0] in ' \n': seg=seg[1:]
    if not seg: continue
    sents.append({'slide':seg[0][2],'runs':[]})
    cur=None
    for c,bd,_ in seg:
        c=' ' if c=='\n' else c
        if cur and cur[1]==bd: cur[0]+=c
        else:
            cur=[c,bd]; sents[-1]['runs'].append(cur)
for i,x in enumerate(sents):
    t=''.join(r[0] for r in x['runs']); x['text']=re.sub(r'\s+',' ',t)
    print(i,x['slide'],len(t),t[:100])
json.dump(sents,open('sents.json','w'),ensure_ascii=False)
