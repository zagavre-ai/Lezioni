# -*- coding: utf-8 -*-
# Dispensa A4 orizzontale (identica alle slide del video, senza il riquadro del prof) + PDF delle mappe, con strato di testo invisibile.
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4, landscape
from PIL import Image
import dati, grafica as g, scene as SC, mappe as M, monta as m
OUT = '/home/user/w/out'; PW, PH = landscape(A4)
def pagina(c, im, righe):
    p = f'{m.LAV}/tmp/dsp_{abs(hash(tuple(righe)))}.jpg'; im.convert('RGB').save(p, quality=92)
    w = PW; h = w * im.height / im.width; c.drawImage(p, 0, (PH - h) / 2, w, h)
    t = c.beginText(30, PH - 40); t.setTextRenderMode(3); t.setFont('Helvetica', 9)
    for r in righe: t.textLine(r)
    c.drawText(t); c.showPage()
def dispensa():
    c = canvas.Canvas(f'{OUT}/Dispensa_Psicologia_Lez5_Parte1.pdf', pagesize=landscape(A4)); c.setTitle(dati.TITOLO); c.setAuthor('Centro Studi Telesio')
    pagina(c, SC.copertina(False), [dati.MATERIA + ' · videolezione', dati.TITOLO, 'Argomenti'] + [a['titolo'] for a in dati.ARGOMENTI])
    pagina(c, SC.argomenti_slide(-1), ['Gli argomenti della lezione'] + [f"{i+1}. {a['titolo']}" for i, a in enumerate(dati.ARGOMENTI)])
    for sid in ['car', 'conc', 'rag', 'pro', 'cre', 'cri', 'tes', 'eva', 'gen', 'teo', 'gol', 'life']:
        s = m.SL[sid]
        for gi, gg in enumerate(m.gruppi(sid)):
            cs = [s['cards'][i] for i in m.schermata(sid, gi)]
            im = g.slide_cards(dati, s['sez'], s['tit'], m.pagina(sid, gi), cs, -1, cam=False)
            pagina(c, im, [s['sez'], s['tit']] + [f'{a}: {b}' for a, b in cs])
    c.save()
def mappe():
    c = canvas.Canvas(f'{OUT}/Mappe_Psicologia_Lez5.pdf', pagesize=landscape(A4)); c.setTitle('Mappe · ' + dati.TITOLO)
    im = SC.copertina(False).convert('RGBA'); from PIL import ImageDraw
    d = ImageDraw.Draw(im); d.text((1100, 160), 'MAPPE', font=g.font('bri', 150), fill=g.BLU)
    pagina(c, im, ['MAPPE', dati.MATERIA, dati.TITOLO])
    for k in ('M1', 'M2', 'M3', 'M4', 'M5'):
        mm = M.configura(k)
        im = M.disegna(mm, {n['id'] for n in mm['nodi']}, set(range(len(mm['archi']))), set(range(len(mm['etich']))), set())
        pagina(c, im, [mm['titolo']] + [n['text'].replace('\n', ' ') for n in mm['nodi']])
    c.save()
if __name__ == '__main__': dispensa(); mappe(); print('ok')
