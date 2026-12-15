import sys
import re
from main import *
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4, landscape
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
pdfmetrics.registerFont(TTFont('Fig', '/root/.fonts/Figtree-Regular.ttf'))
def strip(h): return re.sub(r'<[^>]+>', '', h.replace('<br>', ' ')).replace('&amp;', '&')
def run(video, starts_s, pages_out):
    build_all()
    # costruisci l'elenco delle pagine: (tempo nel video, testo invisibile)
    starts = []; t = 0
    for c in CL: starts.append(t); t += c['n']
    pages = []
    ti = {c['name']: i for i, c in enumerate(CL)}
    for T in TOP:
        n = T['n']
        c = CL[ti[f'P{n}']]; s0 = starts[ti[f'P{n}']] / FPS; ts = c['cards']
        for j, sl in enumerate(T['slides']):
            end = (s0 + ts[j + 1][0] - 0.25) if j + 1 < len(T['slides']) else (s0 + c['n'] / FPS - 0.6)
            pages.append((end, strip(sl['t']) + '. ' + ' '.join(strip(x[2]) for x in sl['cards']) + ' Parole chiave: ' + ', '.join(sl['kw'])))
        a = CL[ti[f'ap{n}']]; sa = starts[ti[f'ap{n}']] / FPS
        ss = sentences(TESTI[AN[n]])
        pages.append((sa + a['n'] / FPS - 0.8, 'Approfondimento. ' + ' '.join(ss)))
        p = CL[ti[f'C{n}3_pillola']]; sp = starts[ti[f'C{n}3_pillola']] / FPS
        pages.append((sp + p['n'] / FPS - 2.2, 'Ripasso. ' + ' '.join(sentences(TESTI[f'S{n}']))))
    for nm, v in (('C90_glossario', 'GL1'), ('C91_ripasso', 'RF1')):
        c = CL[ti[nm]]; s_ = starts[ti[nm]] / FPS
        pages.append((s_ + c['n'] / FPS - 1.4, TESTI[v]))
    # copertina + pagine
    os.makedirs(f'{W}/dis', exist_ok=True)
    cv = canvas.Canvas(pages_out, pagesize=landscape(A4)); Wp, Hp = landscape(A4)
    cov = starts[ti['C01_cover']] / FPS + 5.0
    allp = [(cov, 'Laboratorio dei servizi enogastronomici · Settore cucina. Gastronomia internazionale 1.')] + pages
    for k, (t, txt) in enumerate(allp):
        f = f'{W}/dis/p{k:03d}.png'
        sh(['ffmpeg', '-v', 'error', '-y', '-ss', f'{t:.2f}', '-i', video, '-frames:v', '1', f])
        h = Wp * 1080 / 1920; cv.drawImage(f, 0, (Hp - h) / 2, width=Wp, height=h)
        o = cv.beginText(20, 20); o.setTextRenderMode(3); o.setFont('Fig', 8)
        for line in re.findall(r'.{1,160}(?:\s|$)', txt): o.textLine(line.strip())
        cv.drawText(o); cv.showPage()
    cv.save(); print('dispensa', pages_out, len(allp), 'pagine')
if __name__ == '__main__':
    run(sys.argv[1], None, sys.argv[2])
