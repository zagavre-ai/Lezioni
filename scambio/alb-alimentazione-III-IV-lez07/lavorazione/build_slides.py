import json, sys
sys.path.insert(0,'/tmp/w/prod')
from engine import *
from lez import *
pt=cuts()
print({k:round(v,2) for k,v in pt.items()})
C=cards_finali()
page=Page(f'{HTML}/slide.html')
MEAS="(hs)=>hs.map(h=>{const e=document.createElement('div');e.className='card';e.style.visibility='hidden';e.innerHTML=h;document.getElementById('cards').appendChild(e);const v=e.offsetHeight;e.remove();return v})"
out=[]
for name,topic,a,b in PZ:
    A=pt[a]; B=pt[b]
    cs=[(t,tx) for t,tx in C if A<=t+0.05 and t<B-0.05]
    ca=cl(A); cb=cl(B)
    # raggruppa per sottoargomento
    groups=[]
    for t,tx in cs:
        s=subt(t)
        if groups and groups[-1]['s'] is s: groups[-1]['c'].append((t,tx))
        else: groups.append({'s':s,'c':[(t,tx)]})
    slides=[]
    for g in groups:
        htmls=[bold(tx) for t,tx in g['c']]
        hs=page.pg.evaluate(MEAS,htmls)
        cur=[];tot=0
        def flush():
            global cur,tot
            if cur: slides.append({'title':g['s'][1],'kw':g['s'][2],'cards':cur}); cur=[];tot=0
        for (t,tx),h,html in zip(g['c'],hs,htmls):
            add=h+(22 if cur else 0)
            if cur and (len(cur)>=3 or tot+add>735): flush(); add=h
            cur.append({'t':round(cl(t)-ca,3),'html':html,'h':h}); tot+=add
        flush()
    # tempi della slide
    for i,s in enumerate(slides):
        s['t0']=0.0 if i==0 else s['cards'][0]['t']
        s['t1']=slides[i+1]['cards'][0]['t'] if i+1<len(slides) else round(cb-ca,3)
        # la prima slide di una ripartenza mostra il titolo subito
    kick=('IN QUESTA LEZIONE' if topic==0 else TOPICS[topic-1][1]+' · LA PROFESSORESSA SPIEGA')
    out.append({'name':name,'topic':topic,'a':A,'b':B,'ca':round(ca,3),'dur':round(cb-ca,3),'kicker':kick,'slides':slides})
    print(name,round(A,2),round(B,2),'dur',round(cb-ca,1),'slides',len(slides),'cards',len(cs))
page.close()
json.dump(out,open(f'{PR}/slides.json','w'),ensure_ascii=False)
