import re,html,json
x=open('disp.xml',encoding='utf8').read()
pages=re.split(r'<page number="\d+"[^>]*>',x)[1:]
out=[]
for pi,pg in enumerate(pages):
    if pi==0: continue
    lastTop=None; para=''
    for m in re.finditer(r'<text top="(\d+)" left="(\d+)"[^>]*>(.*?)</text>',pg,re.S):
        top,left,t=int(m.group(1)),int(m.group(2)),m.group(3)
        isb=t.startswith('<b>')
        t=re.sub(r'</?b>|</?i>','',t); t=html.unescape(t)
        if isb: t='⟦'+t.strip()+'⟧'+(' ' if t.endswith(' ') else '')
        # new line: add space unless previous ends with space
        if lastTop is not None and top!=lastTop and not para.endswith(' ') : para+=' '
        para+=t; lastTop=top
    out.append(para)
txt=' '.join(out)
txt=re.sub(r'⟧\s*⟦',' ',txt)
txt=re.sub(r'\s+',' ',txt)
open('pdf_marked.txt','w').write(txt)
print(len(txt)); print(txt[:1500])
