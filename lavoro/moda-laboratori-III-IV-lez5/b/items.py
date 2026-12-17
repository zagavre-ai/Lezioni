import pymupdf, re, json
W='/tmp/claude-0/s/954032300264/scratchpad/lez5/'
d=pymupdf.open(W+'L5.pdf')
items=[]
def runs_of(block):
    rows=[]
    for l in block['lines']:
        s=''
        for sp in l['spans']:
            t=sp['text']
            if not t.strip(): s+=t; continue
            b = 'Bold' in sp['font'] or (sp['flags']&16)
            s+= ('**'+t.strip()+'** ' if b else t)
        rows.append((l['bbox'][0],s.rstrip()))
    return rows
for pn,p in enumerate(d):
    if pn==0:
        items.append({'p':1,'k':'f','t':'I vari procedimenti di realizzazione di un capo possono seguire delle linee manuali e non, la nostra attenzione si rivolge verso il processo di industrializzazione che ha caratterizzato la nuova produzione.','bullet':False}); continue
    ev=[]
    xr={tuple(round(c) for c in i['bbox']):i.get('xref') for i in p.get_image_info(xrefs=True)}
    for b in p.get_text('dict')['blocks']:
        if b['type']==0:
            ev.append((b['bbox'][1],b['bbox'][0],'t',runs_of(b)))
        else: ev.append((b['bbox'][1],b['bbox'][0],'i',b['bbox']))
    ev.sort(key=lambda e:(round(e[0]/6),e[1]))
    for y,x,k,v in ev:
        if k=='i':
            bb=v
            if bb[0]>600 and bb[1]>330: continue
            if (bb[2]-bb[0])<30: continue
            items.append({'p':pn+1,'k':'img','bbox':[round(c,1) for c in bb],'xref':xr.get(tuple(round(c) for c in bb))})
        else:
            txt=[]; inb=False
            for x0,r in v:
                if r.strip() in ('-','•','**-**'): txt.append('\n§ '); inb=True
                elif re.match(r'^\s*[-•]\s*\S',r) and x0<30: txt.append('\n§ '+re.sub(r'^\s*\**[-•]\s*','',r)); inb=True
                elif inb and x0<30: txt.append('\n'+r); inb=False
                else: txt.append(' '+r)
            s=''.join(txt)
            s=re.sub(r'\*\*\s*\*\*',' ',s); s=re.sub(r'\*\* ([,.;:])',r'**\1',s)
            parts=[x.strip() for x in re.split(r'\n',s) if x.strip()]
            for part in parts:
                bullet=part.startswith('§')
                part=part.lstrip('§ ').strip()
                part=re.sub(r'\s+',' ',part)
                # frasi
                ss=re.split(r'(?<=[.!?])\s+(?=[A-ZÀ-Ý0-9«"\*])',part) if not bullet else [part]
                for t in ss:
                    t=t.strip()
                    if len(t)>2: items.append({'p':pn+1,'k':'f','t':t,'bullet':bullet})

# unisce frasi spezzate tra pagine
out=[]
for it in items:
    if out and it['k']=='f':
        j=len(out)-1
        while j>=0 and out[j]['k']=='img': j-=1
        pr=out[j] if j>=0 else None
        if pr and pr['k']=='f' and pr['p']==it['p']-1 and not re.search(r'[.;:!?]\**$',pr['t']) and not it['bullet']:
            pr['t']=pr['t']+' '+it['t']; continue
    out.append(it)
items=out
json.dump(items,open(W+'b/items.json','w'),ensure_ascii=False,indent=0)
print(len(items),sum(1 for i in items if i['k']=='f'),sum(1 for i in items if i['k']=='img'))
for i in items[:14]: print(i)
