# -*- coding: utf-8 -*-
# Dispensa A4 orizzontale identica al video (+ strato di testo invisibile) e PDF delle mappe.
import os, sys, json, html as H
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import costruisci as C, scene_kore as K, motore
from PIL import Image
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4, landscape
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
W = C.W; PG = C.PG
pdfmetrics.registerFont(TTFont('Fig', '/root/.fonts/Figtree-Regular.ttf'))
def cover(nome, mappe=False):
    corpo = f'''<div id="k1">{H.escape(K.MAT)}</div><div id="t1">{H.escape(K.TITOLO)}</div>{'<div id="mp">MAPPE</div>' if mappe else ''}<div id="fig">{K.cornice_img('IMG_COPERTINA','')}</div>'''
    css = '''#k1{position:absolute;left:100px;top:150px;font:700 26px FigB;letter-spacing:.14em;color:#2060AF}#t1{position:absolute;left:96px;top:200px;font:800 128px Bri;color:#2060AF}
#mp{position:absolute;left:100px;top:420px;font:800 90px Bri;color:#0B1530;letter-spacing:.08em}
#fig{position:absolute;right:80px;top:110px;width:700px;height:860px;border-radius:24px;overflow:hidden;box-shadow:0 14px 36px rgba(100,116,139,.35)}'''
    p = K.pagina(nome, corpo, "function render(t){}", css)
    out = f'{PG}/{nome}.png'; motore.png(p, [0], [out]); return out
def pagina_pdf(c, png, txt, w=842, h=595):
    im = Image.open(png).convert('RGB'); tmp = png.replace('.png', '.jpg'); im.save(tmp, quality=90)
    ph = w * 1080 / 1920; y = (h - ph) / 2
    c.drawImage(tmp, 0, y, width=w, height=ph)
    if txt:
        t = c.beginText(20, h - 30); t.setFont('Fig', 8); t.setTextRenderMode(3)
        for riga in txt.splitlines():
            if riga.strip(): t.textLine(riga.strip()[:300])
        c.drawText(t)
    c.showPage()
def raccogli():
    """pagine in ordine: (numero, png, testo)"""
    out = []
    for cid, tipo, p in C.piano():
        if tipo == 'file': continue
        if tipo == 'prof':
            import scene_prof as SP
            D = SP.impagina(cid, p['pag0'])
            for sl in D['slides']:
                png = f'{SP.OUT}/{cid}_p{sl["pag"]}.png'
                txt = D['titolo'] + '\n' + '\n'.join(__import__('re').sub('<[^>]+>', '', c['txt']) for c in sl['cards']) + '\n' + 'Parole chiave: ' + ', '.join(k['k'] for k in sl['kw'])
                out.append((sl['pag'], png, txt))
        else:
            for i in range(p['npag']):
                png = f'{PG}/{cid}/p{i+1}.png'; tx = png.replace('.png', '.txt')
                out.append((p['pag0'] + i, png, open(tx, encoding='utf-8').read() if os.path.exists(tx) else ''))
    return out
def main(outdir):
    os.makedirs(outdir, exist_ok=True); pgs = raccogli()
    c = canvas.Canvas(f'{outdir}/Dispensa_{K.TITOLO}.pdf', pagesize=landscape(A4)); c.setTitle(f'{K.MATERIA} · {K.TITOLO}')
    cv = cover('cover_dispensa'); pagina_pdf(c, cv, K.MAT + '\n' + K.TITOLO)
    for n, png, txt in pgs:
        if n == 1: continue
        pagina_pdf(c, png, txt)
    c.save()
    c = canvas.Canvas(f'{outdir}/Mappe_{K.TITOLO}.pdf', pagesize=landscape(A4)); c.setTitle(f'{K.MATERIA} · {K.TITOLO} · MAPPE')
    pagina_pdf(c, cover('cover_mappe', True), K.MAT + '\nMAPPE\n' + K.TITOLO)
    for cid in ['MAPPA_M1', 'MAPPA_M2', 'MAPPA_M3', 'MAPPA_M4', 'MAPPA_M5', 'MAPPA_FIN']:
        png = f'{PG}/{cid}/p1.png'; pagina_pdf(c, png, open(png.replace('.png', '.txt'), encoding='utf-8').read())
    c.save(); print('ok', len(pgs) + 1, 'pagine')
if __name__ == '__main__': main(sys.argv[1])
