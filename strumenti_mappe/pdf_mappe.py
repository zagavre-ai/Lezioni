#!/usr/bin/env python3
"""PDF delle mappe (A4 orizzontale): copertina della dispensa con «MAPPE», poi una mappa per pagina, piè di pagina materia + «Pagina N».
Uso: python3 pdf_mappe.py DISPENSA.pdf "Materia esatta" uscita.pdf mappa1/mappa_pagina.pdf mappa2/mappa_pagina.pdf ...
La copertina è la prima pagina della dispensa (identica alla copertina delle slide); «Parte N» viene coperto e al suo posto va «MAPPE»."""
import sys, io, os
from pypdf import PdfReader, PdfWriter, Transformation, PageObject
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import pypdfium2 as pdfium
QUI = os.path.dirname(os.path.abspath(__file__)); FONT = os.path.join(QUI, '..', 'kit', 'caratteri', 'Figtree-Bold.ttf')
pdfmetrics.registerFont(TTFont('FigBold', FONT))
disp, materia, out, *mappe = sys.argv[1:]
W, H = 841.89, 595.28
def overlay(fn):
    b = io.BytesIO(); c = canvas.Canvas(b, pagesize=(W, H)); fn(c); c.save(); b.seek(0); return PdfReader(b).pages[0]
# copertina: la pagina della dispensa è resa in immagine (così il vecchio testo «Parte N» non resta nascosto sotto); «Parte N» è coperto e al suo posto va «MAPPE»;
# lo strato di testo invisibile ha solo materia, titolo e «MAPPE»
from PIL import Image, ImageDraw, ImageFont
SC = 3
img = pdfium.PdfDocument(disp)[0].render(scale=SC).to_pil().convert('RGB')
if os.environ.get('COVER_IMG'): img = Image.open(os.environ['COVER_IMG']).convert('RGB').resize(img.size)
px = img.getpixel((int(46 * SC), int(352 * SC)))
dr = ImageDraw.Draw(img)
if not os.environ.get('COVER_IMG'):
  dr.rectangle([44 * SC, 332 * SC, 190 * SC, 372 * SC], fill=px)
  dr.text((50 * SC, 337 * SC), 'MAPPE', font=ImageFont.truetype(FONT, 26 * SC), fill=(255, 230, 0))
titolo = os.environ.get('TITOLO', '')
def cop(c):
    import tempfile
    f = tempfile.mktemp(suffix='.jpg'); img.save(f, quality=92); c.drawImage(f, 0, 0, W, H)
    t = c.beginText(50, 60); t.setTextRenderMode(3); t.setFont('FigBold', 12)
    for r in (materia, titolo, 'MAPPE'): t.textLine(r)
    c.drawText(t)
w = PdfWriter(); w.add_page(overlay(cop))
for n, m in enumerate(mappe, 1):
    src = PdfReader(m).pages[0]; sw, sh = float(src.mediabox.width), float(src.mediabox.height)
    k = W / sw; hh = sh * k
    pg = PageObject.create_blank_page(width=W, height=H)
    pg.merge_transformed_page(src, Transformation().scale(k, k).translate(0, (H - hh) / 2 + 6))
    def piede(c, n=n):
        c.setFillColorRGB(0.043, 0.082, 0.188); c.setFont('FigBold', 9)
        c.drawString(28, 16, materia); c.drawRightString(W - 28, 16, f'Pagina {n}')
    pg.merge_page(overlay(piede)); w.add_page(pg)
w.write(out); print('scritto', out, len(w.pages), 'pagine')
