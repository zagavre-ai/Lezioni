import json, sys, os, re, subprocess
sys.path.insert(0, '/tmp/w/prod')
from engine import *
from lez import *
import vox, spec_voci, seg_info, maps
from seg_scheda import GL
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
pdfmetrics.registerFont(TTFont('Fig', '/root/.fonts/Figtree-Regular.ttf'))

from pypdf import PdfReader, PdfWriter, PageObject, Transformation
VIDEO = sys.argv[1]; OUT = f'{W}/out'; PGD = f'{W}/pages'; os.makedirs(PGD, exist_ok=True)
TL = json.load(open(f'{OUT}/timeline_Parte1.json')); ST = {n: (t, d) for n, t, d in TL}
SL = json.load(open(f'{PR}/slides.json')); SLD = {p['name']: p for p in SL}
PGN = page_order(SL)
strip = lambda h: re.sub(r'<[^>]+>', '', h).replace('&gt;', '>').strip()
pages = []   # (jpg, [testi])
def grab(t, tag, texts):
    f = f'{PGD}/{len(pages):03d}_{tag}.jpg'
    sh(['ffmpeg', '-v', 'error', '-y', '-ss', f'{t:.3f}', '-i', VIDEO, '-frames:v', '1', '-q:v', '2', f])
    pages.append((f, texts))
def last(n, off): s, d = ST[n]; return s + d - off
# copertina dispensa (solo materia e titolo)
def cover_pdf(path, mappe=False):
    pg = Page(f'{HTML}/info.html')
    sp = {'mode': 'cover', 'kicker': MATERIA.upper(), 'title': TITOLO, 'cards': [], 'materia': MATERIA.upper(), 'page': 0, 't0': 0.3, 't1': 9999, 'img': seg_info.imgpath('IMG_COPERTINA')}
    pg.ev(f'load({json.dumps(sp)})'); pg.ev("document.getElementById('tt').style.cssText+=';font-size:104px;top:210px;width:1000px;line-height:1.05'")
    if mappe: pg.ev("var d=document.createElement('div');d.textContent='MAPPE';d.style.cssText='position:absolute;left:60px;top:440px;font:800 80px Bri;color:#0B1530';document.body.appendChild(d)")
    pg.ev('draw(100)'); png = path.replace('.pdf', '.png'); open(png, 'wb').write(pg.shot(False)); pg.close(); return png
if True:
    png = cover_pdf(f'{PGD}/cop.pdf')
    pages.append((png, [MATERIA, TITOLO]))
HP_ = HP
for n, t0, d in TL:
    if n in ('SIGLA', 'SIGLAFIN', 'COP', 'COMPITI_INTRO'): continue
    if n[0] == 'P' and n[1] in '012345' and n in SLD:
        p = SLD[n]
        for s in p['slides']:
            lastc = max(c['t'] for c in s['cards'])
            t = t0 + HP + min(s['t1'] - 0.4, max(lastc + 0.7, s['t1'] - 1.0))
            grab(t, n, [s['title']] + [strip(c['html']) for c in s['cards']] + s['kw'])
    elif re.fullmatch(r'T\d', n): grab(t0 + 2.2, n, [TOPICS[int(n[1]) - 1][2]])
    elif re.fullmatch(r'Q\d', n): grab(t0 + 3.6, n, ['Quiz', 'Cinque domande: serve almeno l’80% per continuare'])
    elif re.fullmatch(r'M\d', n): k = int(n[1]); grab(t0 + d - 1.0, n, [maps.MAPS[k]['title']] + [strip(x['html']) for x in maps.MAPS[k]['nodes']])
    elif re.fullmatch(r'PIL\d', n):
        k = int(n[3]); grab(t0 + d - 0.4, n, [TOPICS[k - 1][2]] + [s for s, v in spec_voci.PIL[k]])
    elif n in seg_info.INS:
        vn, im, ttl = seg_info.INS[n]; sents = vox.split_sents(vox.TXT[vn]); st, D, ph = vox.sentence_starts(vn, sents); L0 = 0.6
        for pgi in range((len(sents) + 2) // 3):
            idx = min(len(sents) - 1, pgi * 3 + 2); tend = (L0 + st[idx + 1] - 0.3) if idx + 1 < len(sents) and idx + 1 < len(st) else L0 + D
            grab(t0 + min(L0 + st[idx] + 1.2, tend), f'{n}{pgi}', [ttl] + sents[pgi * 3:pgi * 3 + 3])
    elif n == 'GLOSS':
        sents = vox.split_sents(vox.TXT['GLOSSARIO']); st, D, ph = vox.sentence_starts('GLOSSARIO', sents)
        for g in range(3):
            i = g * 3 + 2; te = (1.0 + st[i + 2] - 0.4) if i + 1 < len(st) - 0 and g < 2 else 1.0 + D
            grab(t0 + min(1.0 + st[i + 1] + 1.4, te), f'GL{g}', ['Glossario'] + [f'{a}: {b}' for a, b in GL[g * 3:g * 3 + 3]])
    elif n == 'RIPASSO': grab(t0 + d - 0.5, n, ['Ripassiamo la lezione'])
    elif n == 'MAPPAFIN': grab(t0 + d - 0.8, n, ['Le mappe della lezione'] + [maps.MAPS[k]['title'] for k in range(1, 6)])
    elif n == 'VERIFICA': grab(t0 + 3.6, n, ['Verifica di sbarramento', 'Serve almeno l’80% per proseguire'])
    elif n == 'COMPITI':
        comp = json.load(open(f'{W}/out/compiti.json'))['esercizi']
        grab(t0 + d - 1.0, 'CMP1', ['Compiti'] + [e['testo'] for e in comp[3:]] + ['Svolgi i compiti qui sotto e premi Consegna'])
        # prima pagina: al momento del compito tre
        ct, D, ph = vox.cue_times('COMPITI', ['Compito tre', 'Compito quattro'])
        pages.insert(len(pages) - 1, (None, None))
        f = f'{PGD}/{len(pages):03d}_CMP0.jpg'; sh(['ffmpeg', '-v', 'error', '-y', '-ss', f'{t0 + 0.5 + ct[1] - 0.6:.3f}', '-i', VIDEO, '-frames:v', '1', '-q:v', '2', f'{f}'])
        pages[-2] = (f, ['Compiti'] + [e['testo'] for e in comp[:3]])
# PDF dispensa: A4 orizzontale, immagine a tutta larghezza + strato di testo invisibile
PW, PH_ = 842, 595; iw, ih = PW, PW * 9 / 16
c = canvas.Canvas(f'{OUT}/Dispensa_Grassi_e_oli.pdf', pagesize=(PW, PH_)); c.setTitle(f'{MATERIA} · {TITOLO}')
for k, (f, txt) in enumerate(pages):
    c.drawImage(f, 0, (PH_ - ih) / 2, iw, ih)
    tx = c.beginText(20, PH_ - 40); tx.setTextRenderMode(3); tx.setFont('Fig', 10)
    for line in txt: tx.textLine(line)
    c.drawText(tx); c.showPage()
c.save(); print('dispensa pagine', len(pages))
# PDF mappe vettoriale
cover_png = cover_pdf(f'{PGD}/cm.pdf', True)
pg = Page(f'{HTML}/map.html')
def a4(src_page, scale_to_w=True):
    b = PageObject.create_blank_page(None, PW, PH_); s = PW / float(src_page.mediabox.width)
    b.merge_transformed_page(src_page, Transformation().scale(s).translate(0, (PH_ - float(src_page.mediabox.height) * s) / 2)); return b
w = PdfWriter()
c2 = canvas.Canvas(f'{PGD}/cm_pdf.pdf', pagesize=(PW, PH_)); c2.drawImage(cover_png, 0, (PH_ - ih) / 2, iw, ih)
tx = c2.beginText(20, PH_ - 40); tx.setTextRenderMode(3); tx.setFont('Fig', 10)
for l in ['MAPPE', MATERIA, TITOLO]: tx.textLine(l)
c2.drawText(tx); c2.showPage(); c2.save(); w.append(PdfReader(f'{PGD}/cm_pdf.pdf'))
import copy
for k in range(1, 6):
    m = copy.deepcopy(maps.MAPS[k]); m.update({'kicker': 'MAPPA CONCETTUALE', 'materia': MATERIA.upper(), 'page': PGN.get(f'M{k}', 0)})
    for n in m['nodes']: n['t'] = 0; n['t_end'] = 0.0001
    pg.ev(f'load({json.dumps(m)})'); pg.ev('draw(50)')
    pg.pg.pdf(path=f'{PGD}/map{k}.pdf', width='1920px', height='1080px', print_background=True, page_ranges='1')
    w.add_page(a4(PdfReader(f'{PGD}/map{k}.pdf').pages[0]))
pg.close()
w.write(f'{OUT}/Mappe_Grassi_e_oli.pdf'); print('mappe ok')
