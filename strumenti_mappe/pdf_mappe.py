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
# copertina: colore di sfondo campionato accanto a «Parte N», poi copertura + «MAPPE»
img = pdfium.PdfDocument(disp)[0].render(scale=1).to_pil().convert('RGB')
px = img.getpixel((int(46), int(352)))   # sfondo blu notte a sinistra di «Parte N» (px = pt a scala 1)
def cop(c):
    c.setFillColorRGB(px[0] / 255, px[1] / 255, px[2] / 255); c.rect(44, H - 372, 140, 40, stroke=0, fill=1)
    c.setFillColorRGB(1, 0.902, 0); c.setFont('FigBold', 26); c.drawString(50, H - 364, 'MAPPE')
w = PdfWriter(); p0 = PdfReader(disp).pages[0]; p0.merge_page(overlay(cop)); w.add_page(p0)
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
