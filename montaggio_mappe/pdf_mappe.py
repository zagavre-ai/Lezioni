"""PDF delle mappe A4 orizzontale: copertina della dispensa (immagine della slide) con «MAPPE», poi una mappa per pagina. uso: python3 pdf_mappe.py USCITA.pdf"""
import json, os, sys, glob, io, tempfile
from pypdf import PdfReader
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
Q = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, Q); import render_mappa as rm
MAT = 'Tecnologie dei materiali e dei processi produttivi e organizzativi della moda'; TIT = 'Nobilitazione'
for n, f in (('B', 'BricolageGrotesque-ExtraBold.ttf'), ('F', 'Figtree-Bold.ttf')): pdfmetrics.registerFont(TTFont(n, f'{Q}/../kit/tools/mappa_font/{f}'))
W, H = 841.89, 595.276; k = W / 1920; ih = 1080 * k; y0 = (H - ih) / 2; blu = (0x20/255, 0x60/255, 0xAF/255)
c = canvas.Canvas(sys.argv[1], pagesize=(W, H)); c.setTitle(f'{TIT} · Mappe'); c.setAuthor('')
def testo(righe):
    t = c.beginText(20, H - 40); t.setTextRenderMode(3); t.setFont('F', 12)
    for r in righe: t.textLine(r)
    c.drawText(t)
cop = PdfReader(glob.glob(f'{Q}/../consegna/*/Tecnologie_Lez6_Parte1_dispensa.pdf')[0]).pages[0].images[0].image.convert('RGB')
c.drawImage(ImageReader(cop), 0, y0, W, ih); c.setFillColorRGB(*blu); c.setFont('B', 110 * k); c.drawString(1230 * k, y0 + (1080 - 420) * k, 'MAPPE')
testo(['MAPPE', MAT, TIT]); c.showPage()
with tempfile.TemporaryDirectory() as d:
    for n in range(1, 5):
        s = json.load(open(f'{Q}/spec/MAPPA_{n}.json')); p = f'{d}/{n}.png'; rm.stati(s, [([x['id'] for x in s['nodi']], [], p)], 2)
        c.drawImage(p, 0, y0, W, ih); c.setFillColorRGB(*blu); c.setFont('F', 9); c.drawCentredString(W / 2, 24, f'{MAT} · Pagina {n + 1}')
        ordine = {x['id']: x for x in s['nodi']}; L = [s['titolo']]
        for i in [i for q in s['passi'] for i in q]: L += [z for z in [ordine[i]['titolo']] + ordine[i]['righe'] if z]
        testo(L); c.showPage()
c.save(); print('fatto', sys.argv[1])
