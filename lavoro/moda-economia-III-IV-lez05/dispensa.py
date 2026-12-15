# -*- coding: utf-8 -*-
# dispensa A4 orizzontale e PDF delle mappe, con fotogrammi del VIDEO FINALE + strato di testo invisibile
import sys; sys.path.insert(0, '/home/user/w/prod')
import pezzi as P
from lib import *
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4, landscape
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
pdfmetrics.registerFont(TTFont('Fig', '/root/.fonts/Figtree-Regular.ttf')); pdfmetrics.registerFont(TTFont('FigB', '/root/.fonts/Figtree-Bold.ttf'))
import re as _re
def strip(t): return _re.sub(r'<[^>]+>', '', t).replace('•', '-')
def cover_png(label, out):
    from PIL import Image
    sh(['ffmpeg', '-v', 'error', '-y', '-ss', '7', '-i', f'{W}/blue.mp4', '-frames:v', '1', f'{W}/bluebg.png'])
    body = (f"<div style='position:absolute;left:100px;top:120px;font:700 30px FigB;letter-spacing:.2em;color:#FFE600'>{hh.esc(label)}</div>"
            f"<div style='position:absolute;left:100px;top:190px;font:800 210px/1 Bri;color:#fff'>Prodotto</div>"
            f"<div style='position:absolute;left:100px;top:460px;width:880px;font:600 42px/1.25 FigS;color:#BFD2F2'>Economia e marketing delle aziende della moda</div>")
    h = hh.page(body, "body{background:transparent}", "tr")
    jobs = [dict(html=wr('cov_' + label, h), png=f'{W}/st/cov_{label}.png', transp=True)]; shots(jobs)
    ip, real = P.img_path('IMG_COPERTINA'); pn = P.panel(1040, 110, 800, 860, 'pan_cop')
    bg = Image.open(f'{W}/bluebg.png').convert('RGBA'); bg = Image.alpha_composite(bg, Image.open(pn).convert('RGBA'))
    im = Image.open(ip).convert('RGBA'); im.thumbnail((740, 800)); bg.paste(im, (1070 + (740 - im.width) // 2, 140 + (800 - im.height) // 2), im)
    bg = Image.alpha_composite(bg, Image.open(f'{W}/st/cov_{label}.png').convert('RGBA')); bg.convert('RGB').save(out)
def frame(video, t, out): sh(['ffmpeg', '-v', 'error', '-y', '-ss', f'{t:.3f}', '-i', video, '-frames:v', '1', '-q:v', '2', out]); return out
def pagine(video):
    tl = {n: (t, d) for n, t, d in json.load(open(W + '/timeline_Parte1.json'))}
    pg = []   # (png, testo, tipo)
    for k, titolo, a, b in ARGOMENTI:
        iv, evs, total = P.prof_events(k); t0 = tl[f'D{k}'][0]
        for j, (s, st0, cards) in enumerate(evs):
            end = evs[j + 1][1] if j + 1 < len(evs) else total
            pg.append((frame(video, t0 + end - 0.4, f'{W}/dp_s{k}_{j}.jpg'), s['titolo'] + '. ' + ' '.join(c[2] for c in s['cards']) + ' Parole chiave: ' + ', '.join(s['kw']), 'slide'))
        ta, da = tl[f'A{k}']; pg.append((frame(video, ta + da - 1.0, f'{W}/dp_a{k}.jpg'), 'Approfondimento. ' + ' '.join(APCHIPS_TXT(k)), 'altro'))
        tm, dm = tl[f'M{k}']; pg.append((frame(video, tm + dm - 2.0, f'{W}/dp_m{k}.jpg'), 'Mappa. ' + MAPPE[k]['domanda'] + ' ' + ' '.join(strip(x) for x in [MAPPE[k]['centro']] + [r['t'] + ' ' + ' '.join(r['det']) for r in MAPPE[k]['rami']]), 'mappa'))
        tp, dp = tl[f'R{k}']; pg.append((frame(video, tp + dp - 0.6, f'{W}/dp_r{k}.jpg'), 'Ripasso. ' + ' '.join(PILLOLE[k]), 'altro'))
    tg, dg = tl['GLOSS']; 
    for i in range(4): pg.append((frame(video, tg + dg * (0.28 + 0.24 * i) if i < 3 else tg + dg - 0.6, f'{W}/dp_g{i}.jpg'), 'Glossario. ' + VOCI['GLOSSARIO'], 'altro'))
    tr_, dr = tl['RIPFIN']; pg.append((frame(video, tr_ + dr * 0.42, f'{W}/dp_rf0.jpg'), 'Ripasso finale. ' + VOCI['RIPASSO_FINALE'], 'altro')); pg.append((frame(video, tr_ + dr - 0.6, f'{W}/dp_rf1.jpg'), 'Ripasso finale.', 'altro'))
    tf, df = tl['MAPFIN']; pg.append((frame(video, tf + df - 2.0, f'{W}/dp_mf.jpg'), 'Mappa della lezione. Prodotto: ' + ', '.join(a[1] for a in ARGOMENTI), 'mappa'))
    tc, dc = tl['COMPITI']; pg.append((frame(video, tc + dc * 0.4, f'{W}/dp_c0.jpg'), 'Compiti. ' + ' '.join(e['testo'] for e in COMPITI_JSON['esercizi'][:3]), 'altro')); pg.append((frame(video, tc + dc * 0.85, f'{W}/dp_c1.jpg'), 'Compiti. ' + ' '.join(e['testo'] for e in COMPITI_JSON['esercizi'][3:]), 'altro'))
    return pg
def APCHIPS_TXT(k): return [APCH[k][0]] + [c for _, c in APCH[k][1]]
from pezzi import APCHIPS as APCH
def scrivi(pg, out, cover_label, nome):
    c = canvas.Canvas(out, pagesize=landscape(A4)); Wp, Hp = landscape(A4)
    cover_png(cover_label, f'{W}/cover_{cover_label}.png')
    from PIL import Image as _I
    px = _I.open(f'{W}/cover_{cover_label}.png').convert('RGB').getpixel((3, 3)); c.setFillColorRGB(*[v / 255 for v in px]); c.rect(0, 0, Wp, Hp, fill=1, stroke=0)
    c.setTitle(f'{TITOLO} · {MATERIA}'); c.drawImage(f'{W}/cover_{cover_label}.png', 0, (Hp - Wp * 9 / 16) / 2, Wp, Wp * 9 / 16)
    t = c.beginText(20, Hp - 20); t.setTextRenderMode(3); t.setFont('Fig', 10); t.textLine((cover_label + ' ' if cover_label == 'MAPPE' else '') + MATERIA + '. ' + TITOLO); c.drawText(t)
    c.showPage()
    for n, (png, txt, tipo) in enumerate(pg, start=2):
        h = Wp * 9 / 16; y = (Hp - h) / 2 + 6
        c.drawImage(png, 0, y, Wp, h)
        t = c.beginText(20, Hp - 20); t.setTextRenderMode(3); t.setFont('Fig', 10)
        for ln in _re.findall(r'.{1,150}(?:\s|$)', txt): t.textLine(ln.strip())
        c.drawText(t)
        if tipo != 'slide':
            c.setFont('FigB', 9); c.setFillColorRGB(.125, .376, .686); c.drawString(24, 14, f'{MATERIA.upper()} · Pagina {n}')
        c.showPage()
    c.save(); print(out, os.path.getsize(out) / 1e6, 'MB', len(pg) + 1, 'pagine')
if __name__ == '__main__':
    video, outdir = sys.argv[1], sys.argv[2]; os.makedirs(outdir, exist_ok=True)
    pg = pagine(video)
    scrivi(pg, f'{outdir}/Economia_Lez5_dispensa_A4.pdf', 'VIDEOLEZIONE', 'dispensa')
    pm = [(p, t, ty) for (p, t, ty) in pg if ty == 'mappa']
    scrivi(pm, f'{outdir}/Economia_Lez5_mappe_A4.pdf', 'MAPPE', 'mappe')
