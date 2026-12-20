import sys; sys.path.insert(0,'/home/user/work/b')
from eng import *
from scenes_html import *
from render_slides import slide_html
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4, landscape
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
pdfmetrics.registerFont(TTFont('Fig','/root/.fonts/Figtree-Medium.ttf'))
D=B+'/doc'; os.makedirs(D,exist_ok=True)
def cover_doc(r,path,mappe=False):
    t=TITOLO.replace(': ',':<br>')
    kk=f'{MAT} · MAPPE' if mappe else MAT
    body=f'<div class=lg>{LOGO}</div><div class=hr></div><div class=kk>{kk}</div><div class=tt style="top:330px">{t}</div><div class=ul style="top:590px"></div>'
    if mappe: body+='<div style="position:absolute;left:80px;top:640px;font:800 70px Bri;color:#2060AF;letter-spacing:.08em">MAPPE</div>'
    r.shot(body,CCSS,path)
def pdf(out,pages):
    """pages: [(png, testo_invisibile)]"""
    W_,H_=landscape(A4)
    c=canvas.Canvas(out,pagesize=(W_,H_))
    for p,txt in pages:
        h=W_*1080/1920
        c.drawImage(p,0,(H_-h)/2,width=W_,height=h)
        if txt:
            t=c.beginText(20,H_-30); t.setTextRenderMode(3); t.setFont('Fig',8)
            for line in txt.split('\n'): t.textLine(line)
            c.drawText(t)
        c.showPage()
    c.save()
def main():
    with R() as r:
        pg=[]; cp=D+'/cov.png'; cover_doc(r,cp); pg.append((cp,f'{MAT}\n{TITOLO}'))
        # argomenti
        p=D+'/arg.png'; cover(r,p,prof=False,vis=4,page=2); pg.append((p,'Argomenti\n'+'\n'.join(ARGS)))
        for sid in ORDER:
            s=SLIDES[sid]; p=f'{D}/{sid}.png'
            b,c=slide_html(sid,None,prof=False); r.shot(b,c,p)
            txt=s['t']+'\n'+'\n'.join(l+rest+' '+' '.join(bu) for l,rest,bu in s['cards'])+'\nParole chiave: '+', '.join(s['kw'])
            pg.append((p,txt))
        pdf(f'{B}/Dispensa_Scienze_umane_La_sociologia.pdf',pg)
        mp=[]; cp2=D+'/covm.png'; cover_doc(r,cp2,True); mp.append((cp2,f'{MAT} · MAPPE\n{TITOLO}'))
        for k in (1,2,3,4):
            p=f'{D}/m{k}.png'; map_png(r,p,k,set(MAPS[k]['nodes']),page=k+1)
            nd=MAPS[k]['nodes']; mp.append((p,MAPS[k]['q']+'\n'+'\n'.join(v[4] for v in nd.values())))
        pdf(f'{B}/Mappe_Scienze_umane_La_sociologia.pdf',mp)
main()
