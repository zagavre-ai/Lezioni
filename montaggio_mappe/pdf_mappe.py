#!/usr/bin/env python3
"""pdf_mappe.py USCITA.pdf : PDF delle mappe, A4 orizzontale, tutto vettoriale con testo selezionabile.
Copertina come quella delle slide (stessi testi, colori e acquerello) più la scritta MAPPE; poi una mappa per pagina."""
import sys, json, os, io, tempfile
OUT = os.path.abspath(sys.argv[1]); Q = os.path.dirname(os.path.abspath(__file__))
src = open(f'{Q}/render_mappa.py').read().rsplit('main()', 1)[0]; __file__ = f'{Q}/render_mappa.py'; exec(src)
from pypdf import PdfReader, PdfWriter
PH = 1358; MAT = 'TECNOLOGIE DEI MATERIALI E DEI PROCESSI PRODUTTIVI E ORGANIZZATIVI DELLA MODA'
PIE = lambda n: f'<div style="position:absolute;left:60px;right:60px;top:{PH - 78}px;display:flex;justify-content:space-between;font-family:Figtree;font-weight:700;font-size:24px;letter-spacing:.8px;color:#2060AF"><span>{MAT}</span><span>{n}</span></div>'
COP = f'''<!doctype html><meta charset=utf-8><title>Nobilitazione, Parte II · Mappe</title><style>{css()}@page{{margin:0}}*{{box-sizing:border-box;margin:0}}body{{width:1920px;height:{PH}px;background:#fff;position:relative;overflow:hidden;font-family:Figtree;color:{NOTTE}}}div{{position:absolute}}</style>
<div style="left:101px;top:170px;font-weight:700;font-size:30px;letter-spacing:4.4px;color:#2060AF">TECNICO SISTEMA MODA · III ANNO</div>
<div style="left:98px;top:224px;font-family:'Bricolage Grotesque';font-weight:800;font-size:128px;line-height:1.1">Nobilitazione</div>
<div style="left:101px;top:384px;font-weight:600;font-size:42px;color:#2060AF">Parte II</div>
<div style="left:101px;top:500px;font-family:'Bricolage Grotesque';font-weight:800;font-size:96px;color:#2060AF;border-bottom:12px solid #FFE600;line-height:1.15">MAPPE</div>
<img src="file://{Q}/IMG_T0_copertina.png" style="position:absolute;left:1000px;top:390px;width:860px">{PIE('')}'''
w = PdfWriter()
with sync_playwright() as p, tempfile.TemporaryDirectory() as t:
    b = p.chromium.launch(executable_path='/opt/pw-browsers/chromium'); pg = b.new_page(viewport={'width': 1920, 'height': PH})
    def pagina_pdf(h):
        open(f'{t}/p.html', 'w').write(h); pg.goto(f'file://{t}/p.html'); pg.wait_for_timeout(500)
        d = pg.pdf(width='297mm', height='210mm', scale=297 / 25.4 * 96 / 1920, print_background=True, margin=dict(top='0', bottom='0', left='0', right='0'))
        r = PdfReader(io.BytesIO(d)); w.add_page(r.pages[0]); return len(r.pages)
    nn = [pagina_pdf(COP)]
    for i in range(1, 6):
        s = json.load(open(f'{Q}/spec/mappa_{i}.json')); h = pagina(s, [n['id'] for n in s['nodi']], [], 34)
        h = h.replace('height:1080px;background:#fff', f'height:{PH}px;background:#fff', 1).replace('</style>', '@page{margin:0}#sp{position:absolute;left:0;top:0;width:1920px;height:1080px}</style>', 1).replace('<div id=tit>', '<div id=sp><div id=tit>', 1)
        h = h.replace('<script>', '</div><script>', 1).replace('window.__ok=1;', "document.getElementById('sp').style.top='100px';window.__ok=1;") + PIE(f'Pagina {i + 1}')
        nn.append(pagina_pdf(h))
    b.close()
w.add_metadata({'/Title': 'Nobilitazione, Parte II · Mappe'}); w.write(OUT); print('pagine per foglio', nn, OUT)
