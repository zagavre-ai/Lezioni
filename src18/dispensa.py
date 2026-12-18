# Dispensa A4 orizzontale identica alle slide del video (senza riquadro del prof) + testo invisibile; PDF delle mappe a parte
import sys, os, json, subprocess
sys.path.insert(0, '/tmp/w/build')
import lib
lib.DRAW_CAM = False
import pieces as P, content as K
from PIL import Image, ImageDraw
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.pagesizes import A4, landscape

pdfmetrics.registerFont(TTFont('Fig', '/root/.fonts/Figtree-Regular.ttf'))
PW, PH = landscape(A4)   # 841.89 x 595.28
OUT = '/tmp/w/build/consegna'; os.makedirs(OUT, exist_ok=True)

def gloss_pages():
    pages = [[0, 1, 2], [3, 4, 5], [6, 7], [8, 9]]; out = []
    S = P.sentences(P.VOCI['GL_GLOSSARIO']); GL = [tuple(x.split(': ', 1)) for x in S[1:]]
    for pi in range(4):
        im = lib.base('Glossario', P.pg(f'gloss{pi}'), False); y = lib.title(im, 'Glossario', 186, maxw=1700)
        for k in pages[pi]:
            t, d = GL[k]; h = lib.draw_card(im, 80, y, 1760, t, d, 'n'); y += h + 22
        out.append(im)
    return out

def pages():
    L = []
    def grab(im): t = list(lib.REC); lib.REC.clear(); L.append((im, t))
    lib.REC.clear()
    grab(P.cover_img(True, 5, None))
    grab(P.build_agenda_im())
    for i in range(1, 6):
        for p in K.ORDINE[i]:
            if p.startswith('T'):
                Pz = K.PEZZI_PROF[p]
                for si, sc in enumerate(Pz['scene']): grab(P.slide_cards(sc[1], None, Pz['label'], P.pg(f'{p}_{si}')))
            else: grab(P.approf_frame(p))
    for im in gloss_pages(): grab(im)
    return L

def pdf_from(L, path, titolo):
    s = PW / 1920.0; off = (PH - 1080 * s) / 2
    c = canvas.Canvas(path, pagesize=(PW, PH)); c.setTitle(titolo); c.setAuthor("Centro Studi Telesio"); c.setSubject("Psicologia")
    tmpd = '/tmp/w/build/work/disp'; os.makedirs(tmpd, exist_ok=True)
    for k, (im, texts) in enumerate(L):
        jp = f'{tmpd}/p{k:02d}.jpg'; im.convert('RGB').save(jp, quality=90)
        c.drawImage(jp, 0, off, width=PW, height=1080 * s)
        t = c.beginText(); t.setTextRenderMode(3); t.setFont('Fig', 8)
        texts = sorted(texts, key=lambda r: 2 if r[2] >= 1000 else (1 if r[1] >= 1428 else 0))
        for txt, x, y, size in texts:
            t.setTextOrigin(x * s, PH - (off + (y + size) * s)); t.textLine(txt)
        c.drawText(t); c.showPage()
    c.save()

if __name__ == '__main__':
    L = pages()
    pdf_from(L, f'{OUT}/Psicologia_Lez1_dispensa_A4.pdf', 'Psicologia · Introduzione alle scienze umane')
    print('dispensa pagine', len(L))
