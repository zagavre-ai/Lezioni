import sys, io, json
sys.path.insert(0, '/tmp/w')
from PIL import Image, ImageDraw
import slides_lez8 as S, lib, mappa_lez8 as M
from lib import font, text_sp, GIALLO, BIANCO, NOTTE, sfondo_blu
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.utils import ImageReader
import pieces_k as K
PW, PH = landscape(A4)

def cover(mappe=False):
    im = sfondo_blu(); fg = S.cover_fg(False)
    if mappe:
        d = ImageDraw.Draw(fg)
        text_sp(d, (1400, 190), 'MAPPE', font('figb', 44), GIALLO, sp=8)
    im.alpha_composite(fg)
    return im

def page(c, im, testo, num=None, footer_scuro=False):
    im = im.convert('RGB')
    w = PW; h = w * im.height / im.width
    y = (PH - h) / 2
    buf = io.BytesIO(); im.resize((1920, 1080), Image.LANCZOS).save(buf, 'JPEG', quality=90); buf.seek(0)
    c.drawImage(ImageReader(buf), 0, y, w, h)
    t = c.beginText(20, 20); t.setTextRenderMode(3); t.setFont('Helvetica', 6)
    for line in testo.split('\n'): t.textLine(line)
    c.drawText(t)
    c.showPage()

def testo_slide(k):
    if k.startswith('img_'):
        f, aut, tit, dett = S.IMG[k[4:]]; return f'{aut}\n{tit}\n{dett}'
    s = S.TXT[k]
    return s['titolo'] + '\n' + '\n'.join(''.join(t for t, _ in c) for c in s['cards'])

def dispensa(out='/tmp/w/consegna/Storia_arte_Lez8_dispensa.pdf'):
    c = canvas.Canvas(out, pagesize=(PW, PH)); c.setTitle("L'Espressionismo nordico"); c.setAuthor('Centro Studi Telesio')
    page(c, cover(), "Storia dell'arte V\nL'Espressionismo nordico\n" + '\n'.join(S.ARG.values()))
    for k in S.ORDINE:
        if k == 'img_s9': im = S.slide_img2('both'); tx = "L'Espressionismo in due immagini\nErnst Ludwig Kirchner: Manifesto per una mostra della Brücke\nFranz Marc e Vasilij Kandinskij: Illustrazione per l'Almanacco del Cavaliere Azzurro, 1912"
        elif k.startswith('img_'): im = S.slide_img(k[4:]); tx = testo_slide(k)
        else: im = S.slide_card(k, None); tx = testo_slide(k)
        page(c, im, tx)
    # schede di ripasso e glossario (stesso aspetto del video), in fondo
    n = len(S.ORDINE) + 2
    def dark(im, tx):
        nonlocal n
        base = sfondo_blu(); base.alpha_composite(im)
        d = ImageDraw.Draw(base)
        text_sp(d, (90, 1030), "STORIA DELL'ARTE V", font('figb', 22), (170, 195, 235), sp=3)
        d.text((1700, 1026), f'Pagina {n}', font=font('figb', 22), fill=(170, 195, 235)); n += 1
        page(c, base, tx)
    for a in range(1, 7):
        vn = K.vname(f'A{a}_PILLOLA'); ss = K.sents(K.TESTI[vn]); rows = [K.cifre(K.strip_ord(x)) for x in ss[1:]]
        dark(K.scheda_fit('Ripasso', f'Pillola · {S.ARG_BREVE[a]}', rows, len(rows)), ' '.join(rows))
    for base in ('G_GLOSSARIO_1', 'G_GLOSSARIO_2'):
        ss = K.sents(K.TESTI[base]); rows = [K.cifre(x) for x in (ss[1:] if base.endswith('1') else ss)]
        dark(K.scheda_fit('Glossario', 'Le parole della lezione', rows, len(rows), size=38), ' '.join(rows))
    vn = K.vname('R_RIPASSO_FINALE'); ss = K.sents(K.TESTI[vn]); rows = [K.cifre(K.strip_ord(x)) for x in ss[1:]]
    dark(K.scheda_fit('Ripasso finale', 'Argomento per argomento', rows[:3], 3, size=42), ' '.join(rows[:3]))
    dark(K.scheda_fit('Ripasso finale', 'Argomento per argomento', rows[3:], 3, size=42), ' '.join(rows[3:]))
    c.save()

def mappe(out='/tmp/w/consegna/Storia_arte_Lez8_mappe.pdf'):
    c = canvas.Canvas(out, pagesize=(PW, PH)); c.setTitle("L'Espressionismo nordico · Mappe"); c.setAuthor('Centro Studi Telesio')
    page(c, cover(True), "MAPPE\nStoria dell'arte V\nL'Espressionismo nordico")
    import viste as V
    for v in 'ABC':
        im = V.disegna_v(v)
        ids = V.VIEWS[v]
        tx = M.TITOLO + '\n' + '\n'.join(' '.join(M.N[i]['testo']) if isinstance(M.N[i]['testo'], list) else M.N[i]['testo'] for i in ids)
        page(c, im, tx)
    tx = M.TITOLO + '\n' + '\n'.join(' '.join(v['testo']) if isinstance(v['testo'], list) else v['testo'] for v in M.N.values())
    page(c, V.intera(), tx)
    c.save()

if __name__ == '__main__':
    dispensa(); mappe(); print('ok')
