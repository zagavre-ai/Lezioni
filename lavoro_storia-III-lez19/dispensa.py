import sys,os,html,json
sys.path.insert(0,'.')
import slides as S
from slides import *
import maps as MP
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4,landscape
from reportlab.lib.utils import ImageReader
def flat(sid):
    h=slide_html(sid,-1,PAG[sid],'%02d · %s'%(SCR[sid]['arg'],ARGS[SCR[sid]['arg']-1]))
    h=h.replace('<div class=camshadow></div>','').replace('class=fascia','class=fascia style="display:none"')
    h=h.replace('<div class="card">','<div class="card" style="opacity:1">')
    return h.replace('class="card"','class="card" style="opacity:1"')
def pdfpage(c,png,testo):
    W,H=landscape(A4); c.drawImage(ImageReader(png),0,0,W,H)
    t=c.beginText(20,H-30); t.setTextRenderMode(3); t.setFont('Helvetica',8)
    for l in testo: t.textLine(l[:200])
    c.drawText(t); c.showPage()
def testo_di(sid):
    sc=SCR[sid]; return [sc['title']]+sc.get('cards',[sc.get('cap','')])
def coverd(extra=''):
    h=frame('Storia III',1,False)
    h=h.replace('<div class=fl>%s</div><div class=fr>Pagina 1</div>'%MATERIA,'<div class=fl>%s</div><div class=fr>Pagina 1</div>'%MATERIA)
    h+=('<div style="position:absolute;left:80px;top:200px;font-weight:700;font-size:40px;letter-spacing:.2em;color:#E8683C">%s</div>'%extra if extra else '')
    h+='<div style="position:absolute;left:80px;top:300px;width:1700px;font-family:BG;font-weight:800;font-size:96px;line-height:1.08">%s</div><div class=bar style="top:620px"></div>'%html.escape(TITOLO)
    return h
if __name__=='__main__':
    os.makedirs('dsp',exist_ok=True); jobs=[(coverd(),'dsp/cover.png'),(coverd('MAPPE'),'dsp/cover_mappe.png')]
    for sid in ORDINE:
        if sid in SCR: jobs.append((flat(sid),f'dsp/{sid}.png'))
        else: jobs.append((MP.map_html(sid,None),f'dsp/{sid}.png'))
    render_states(jobs)
    c=canvas.Canvas('dsp/Storia_Lez19_dispensa_A4.pdf',pagesize=landscape(A4)); c.setTitle(TITOLO)
    pdfpage(c,'dsp/cover.png',['Storia III',TITOLO])
    for sid in ORDINE: pdfpage(c,f'dsp/{sid}.png',testo_di(sid) if sid in SCR else [MP.MAPS[sid]['title']]+[n['t'] for n in MP.MAPS[sid]['nodes']])
    c.save()
    c=canvas.Canvas('dsp/Storia_Lez19_mappe_A4.pdf',pagesize=landscape(A4)); c.setTitle('MAPPE · '+TITOLO)
    pdfpage(c,'dsp/cover_mappe.png',['MAPPE','Storia III',TITOLO])
    for m in ('M1','M2','M3'): pdfpage(c,f'dsp/{m}.png',[MP.MAPS[m]['title']]+[n['t'] for n in MP.MAPS[m]['nodes']])
    c.save(); print('pdf ok')
