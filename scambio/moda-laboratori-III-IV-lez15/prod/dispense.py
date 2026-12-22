# Dispensa A4 (fermi immagine del video finale + testo invisibile) e PDF delle mappe
import sys, json, os, re, html, subprocess, shutil
sys.path.insert(0, '/home/user/w/prod')
import contenuti as C
from engine import Browser, FONTS
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4, landscape
O = '/home/user/w/out'; D = f'{O}/disp'; os.makedirs(D, exist_ok=True)
W, H = landscape(A4)
def plain(s): return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'</?(b|i|em|strong|span)[^>]*>', '', s or '')))).strip()
def lat(s): return s.encode('latin-1', 'replace').decode('latin-1').replace('?', ' ') if s else ''
def pj(pid):
    p = f'{O}/np/{pid}.json'; return json.load(open(p if os.path.exists(p) else f'{O}/{pid}.json'))
def pagine_video(tl):
    """tl: [(pezzo, inizio, durata)]. Ritorna [(pagina, tempo, testo)] in ordine."""
    out = []
    for p, st, d in tl:
        if p in ('SIG', 'SF', 'D0'): continue
        j = pj(p); P = j.get('P', {})
        if not P and p[0] != 'D': continue
        if p == 'C': out.append((1, st + min(6, d - 3), [P['titolo']] + P['sotto'].split('\n')))
        elif p[0] == 'D':
            sl = j['slides']
            for k, s in enumerate(sl):
                fine = (sl[k + 1]['t0'] if k + 1 < len(sl) else j['dur']) - 0.6
                out.append((s['pagina'], st + max(s['t0'] + 0.5, fine), [plain(c) for c in s['cards']]))
        elif p[0] == 'T': out.append((P['pagina'], st + 3.2, [P['num'], P['titolo']]))
        elif p[0] == 'I': out.append((P['pagina'], st + d - 3.2, [P['label'], P['domanda']] + [c for c in P['cap'] if c]))
        elif p[0] == 'M': out.append((P['pagina'], st + d - 3.0, [P['label'], P['domanda']] + [plain(' '.join(n['righe'])) for n in P['nodi']]))
        elif p[0] in 'RGA' or p in ('RF',) or p == 'CP':
            for k, pg in enumerate(P['pagine']):
                tt = [P.get('tag', ''), P['titolo']] + [plain(i['html']) for i in pg['items']]
                te = max(i['t1'] for i in pg['items']) + 0.5
                out.append((P['pagina'] + (k if p in ('G', 'CP') else 0), st + min(te, d - 2.5), tt))
        elif p[0] == 'Q' or p == 'V':
            for q in P['domande']:
                tq = (q['t2'] - 1.0) if p == 'V' else q['t1'] + 0.8
                out.append((q['pagina'], st + min(tq, d - 2.5), [q['testo']] + q['opz']))
        elif p == 'CPI': out.append((P.get('pagina', 0) or 0, st + 2.0, [P['num'], P['titolo']]))
    return out
def dispensa(video, tl, out_pdf, materia=C.MATERIA, titolo=C.TITOLO):
    pg = pagine_video(tl); pg.sort(key=lambda x: x[1])
    cv = canvas.Canvas(out_pdf, pagesize=(W, H)); cv.setTitle(f'{materia} · {titolo}')
    # copertina
    still_cover(f'{D}/cover.jpg', C.MATERIA, titolo, None)
    pag_img = [(f'{D}/cover.jpg', [materia, titolo])]
    for n, t, tx in pg:
        f = f'{D}/p_{n:03d}_{int(t*100)}.jpg'
        if not os.path.exists(f): subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{t:.2f}', '-i', video, '-frames:v', '1', '-q:v', '2', f], check=True)
        pag_img.append((f, tx))
    for f, tx in pag_img:
        h = W * 9 / 16; cv.drawImage(f, 0, (H - h) / 2, W, h)
        o = cv.beginText(10, H - 14); o.setTextRenderMode(3); o.setFont('Helvetica', 6)
        for l in tx: o.textLine(lat(l)[:400])
        cv.drawText(o); cv.showPage()
    cv.save(); print('dispensa', out_pdf, len(pag_img), 'pagine')
def still(html_file, P, t, out):
    with Browser() as br:
        pg = br.page(); pg.add_init_script('window.P=' + json.dumps(P, ensure_ascii=False)); pg.goto('file://' + html_file); pg.wait_for_timeout(400)
        pg.evaluate(FONTS); pg.evaluate('window.init&&window.init()'); pg.wait_for_timeout(200); pg.evaluate(f'render({t})'); pg.wait_for_timeout(150)
        pg.screenshot(path=out, type='jpeg', quality=93); pg.close()
def still_cover(out, materia, titolo, kicker, img=None):
    P = dict(titolo=titolo, sotto=materia, img=img, pagina=1)
    if kicker: P['kicker'] = kicker
    still('/home/user/w/prod/cover.html', P, 6.0, out)
def mappe_pdf(tl, out_pdf, titolo=C.TITOLO, materia=C.MATERIA):
    cv = canvas.Canvas(out_pdf, pagesize=(W, H)); cv.setTitle(f'MAPPE · {materia} · {titolo}')
    still_cover(f'{D}/cover_mappe.jpg', materia, titolo, 'MAPPE · ' + materia.upper(), None)
    items = [(f'{D}/cover_mappe.jpg', ['MAPPE', materia, titolo])]
    for pid in ['M1', 'M2', 'M3', 'M4', 'MF']:
        j = pj(pid)
        if 'P' not in j: continue
        P = j['P']; tf = max(n['t1'] for n in P['nodi']) + 1.0
        f = f'{D}/map_{pid}.jpg'; still('/home/user/w/prod/mappa.html', P, tf, f)
        items.append((f, [P['label'], P['domanda']] + [plain(' '.join(n['righe'])) for n in P['nodi']]))
    for f, tx in items:
        h = W * 9 / 16; cv.drawImage(f, 0, (H - h) / 2, W, h)
        o = cv.beginText(10, H - 14); o.setTextRenderMode(3); o.setFont('Helvetica', 6)
        for l in tx: o.textLine(lat(l)[:400])
        cv.drawText(o); cv.showPage()
    cv.save(); print('mappe', out_pdf)
if __name__ == '__main__':
    a = json.load(open(f'{O}/assembla.json')); tl = a['ctimeline']; v = sys.argv[1]
    dispensa(v, tl, sys.argv[2]); mappe_pdf(tl, sys.argv[3])
