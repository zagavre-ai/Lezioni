import json, re, os
import content as C, slides, bt
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.utils import ImageReader
os.makedirs('dsp',exist_ok=True)
PG=bt.PG; CH=bt.CH
specs={}; order=[]  # (nome, pagina, testo)
base=dict(foot=C.MATERIA,cam=False)
specs['d_cover']=dict(base,kick="Scienze umane · Videolezione",title=C.TITOLO,tfs=84,cards=[],active=None,page=0)
order.append(('d_cover',0,f"Scienze umane. {C.TITOLO}"))
specs['d_arg']=dict(base,kick="Scienze umane · Argomenti",title="Gli argomenti di oggi",tfs=64,cards=[("",x) for x in C.ARGOMENTI],numbered=True,active=None,allon=True,page=2)
order.append(('d_arg',2,"Gli argomenti di oggi. "+" ".join(f"{i+1}. {x}." for i,x in enumerate(C.ARGOMENTI))))
seen=set()
for key in ['A1','A2','A3','A4']:
    p=C.PEZZI[key]
    for t,sl,card in p['ev']:
        ci,_=bt.locate(sl,card)
        if (sl,ci) in seen: continue
        seen.add((sl,ci)); ch=CH[sl][ci]; cards=[C.SL[sl][1][j] for j in ch]; n=f'd_s{sl}_{ci}'
        specs[n]=dict(base,kick=f"{p['arg']:02d} · {C.ARG_BREVE[p['arg']-1]}",title=C.SL[sl][0],cards=cards,active=None,allon=True,page=PG[(sl,ci)])
        order.append((n,PG[(sl,ci)],C.SL[sl][0]+'. '+' '.join((a+': ' if a else '')+b for a,b in cards)))
import bk
cs=[j for j in bk.jobs if j['name']=='COMPITI'][0]['compspec']
for i,s in enumerate(cs):
    n=f'd_c{i}'; specs[n]=dict(s,allon=True); order.append((n,s['page'],s['title']+'. '+s['cards'][0][1]))
slides.render(specs,'dsp')
order.sort(key=lambda x:(x[1] if x[0]!='d_cover' else 0))
def pdf(out,items):
    W,H=landscape(A4);c=canvas.Canvas(out,pagesize=(W,H))
    for n,pg,txt in items:
        c.drawImage(ImageReader(f'dsp/{n}.png'),0,0,W,H)
        t=c.beginText(20,H-30);t.setTextRenderMode(3);t.setFont('Helvetica',8)
        for ln in re.findall(r'.{1,150}(?:\s|$)',txt): t.textLine(ln.strip())
        c.drawText(t);c.showPage()
    c.save()
pdf('out/Scienze_umane_Lez23_slide.pdf',order)
print(len(order),'pagine')
