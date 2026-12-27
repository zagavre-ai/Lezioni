import re, json, pdfplumber
PDF="/tmp/claude-0/s/518906046507/scratchpad/mat/Lezione 9/Lezione 9 - Bevande.pptx.pdf"
def load():
    pages=[]
    with pdfplumber.open(PDF) as p:
        for i,pg in enumerate(p.pages,1):
            pages.append((pg.extract_text() or '').replace('\u00a0',' '))
    return pages
PROT=[('U.A.','U§A§'),('I.G.','I§G§'),('etc.','etc§'),('Dom Pérignon','Dom§Pérignon'),('a.C.','a§C§')]
def units(pages):
    lines=[]
    for pi,t in enumerate(pages,1):
        if pi==1: continue
        for l in t.split('\n'):
            l=re.sub(r'\s+',' ',l).strip()
            if l: lines.append((pi,l))
    # build raw items: bullets start with '- '
    items=[]; cur=None
    for pi,l in lines:
        if l.startswith('- '):
            if cur: items.append(cur)
            cur={'p':pi,'t':l[2:],'b':True}
        else:
            if cur and cur['b'] and not re.search(r'[;:.]$',cur['t']) :
                cur['t']+=' '+l   # continuation of bullet across line
            elif cur and cur['b'] is False and not re.search(r'[.:;]$',cur['t']):
                cur['t']+=' '+l
            elif cur and cur['b'] and re.search(r'[;:]$',cur['t']) is None and False:
                pass
            else:
                # new paragraph line: join to previous paragraph if previous text not ended with sentence end
                if cur and not cur['b'] and not re.search(r'[.:?!]$',cur['t']):
                    cur['t']+=' '+l
                else:
                    if cur: items.append(cur)
                    cur={'p':pi,'t':l,'b':False}
    if cur: items.append(cur)
    return items
def split_sent(t):
    for a,b in PROT: t=t.replace(a,b)
    parts=re.split(r'(?<=[.!?])\s+(?=[A-ZÀ-Ý«"\'(])',t)
    return [p.replace('§','.') if False else p for p in parts]
def restore(s):
    for a,b in PROT: s=s.replace(b,a)
    return s
def build():
    pages=load(); its=units(pages); out=[]
    for it in its:
        if it['b']:
            out.append({'p':it['p'],'t':restore(it['t']),'b':True})
        else:
            for s in split_sent(it['t']):
                out.append({'p':it['p'],'t':restore(s),'b':False})
    return out
if __name__=='__main__':
    o=build(); json.dump(o,open('units.json','w'),ensure_ascii=False,indent=0)
    print(len(o)); 
    for i,u in enumerate(o): print(i,u['p'],'B' if u['b'] else '-',len(u['t'].split()),u['t'][:90])
