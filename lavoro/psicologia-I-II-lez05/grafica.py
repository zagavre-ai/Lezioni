# -*- coding: utf-8 -*-
# Grafica Telesio (modello Spagnolo / Letteratura V lez19): slide bianche, schede blu scuro, fascia gialla.
import os, math, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
W, H = 1920, 1080
BN = (11, 21, 48); BLU = (32, 96, 175); GIALLO = (255, 230, 0); BIANCO = (255, 255, 255)
GRIGIO = (92, 102, 122); CARD_OFF = (244, 247, 252); BORDO_OFF = (214, 223, 238)
F = '/root/.fonts/'
_fc = {}
def font(nome, size):
    k = (nome, size)
    if k not in _fc:
        f = {'fig': 'Figtree-Regular.ttf', 'figm': 'Figtree-Medium.ttf', 'figs': 'Figtree-SemiBold.ttf', 'figb': 'Figtree-Bold.ttf',
             'fige': 'Figtree-ExtraBold.ttf', 'bri': 'BricolageGrotesque-ExtraBold.ttf', 'brib': 'BricolageGrotesque-Bold.ttf'}[nome]
        _fc[k] = ImageFont.truetype(F + f, size)
    return _fc[k]
QUI = os.path.dirname(os.path.abspath(__file__))
_logo = {}
def logo(colore='blu', h=56):
    k = (colore, h)
    if k not in _logo:
        im = Image.open(f'{QUI}/logo_{colore}.png').convert('RGBA'); w = int(im.width * h / im.height)
        _logo[k] = im.resize((w, h), Image.LANCZOS)
    return _logo[k]

def wrap(d, testo, fnt, maxw):
    righe = []; cur = ''
    for p in testo.split(' '):
        t = (cur + ' ' + p).strip()
        if d.textlength(t, font=fnt) <= maxw: cur = t
        else:
            if cur: righe.append(cur)
            cur = p
    if cur: righe.append(cur)
    return righe

def spaziato(d, xy, s, fnt, fill, sp=3):
    x, y = xy
    for ch in s:
        d.text((x, y), ch, font=fnt, fill=fill); x += d.textlength(ch, font=fnt) + sp
    return x

def larg_sp(d, s, fnt, sp=3): return sum(d.textlength(c, font=fnt) + sp for c in s)

def ombra(im, box, raggio=14, sfuoca=22, off=(0, 10), alpha=70, col=(80, 92, 120)):
    x0, y0, x1, y1 = box
    lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); dd = ImageDraw.Draw(lay)
    dd.rounded_rectangle((x0 + off[0], y0 + off[1], x1 + off[0], y1 + off[1]), raggio, fill=col + (alpha,))
    lay = lay.filter(ImageFilter.GaussianBlur(sfuoca)); im.alpha_composite(lay)

def fascia_nome(im, nome, ruolo, xy=(1428, 468)):
    # fascia gialla leggermente inclinata sotto il riquadro del docente
    w, h = 412, 108
    b = Image.new('RGBA', (w + 80, h + 80), (0, 0, 0, 0)); d = ImageDraw.Draw(b)
    sh = Image.new('RGBA', b.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle((44, 52, 44 + w, 52 + h), 10, fill=(80, 92, 120, 80))
    sh = sh.filter(ImageFilter.GaussianBlur(10)); b.alpha_composite(sh)
    d.rounded_rectangle((40, 40, 40 + w, 40 + h), 10, fill=GIALLO)
    d.text((62, 52), nome, font=font('bri', 34), fill=BN)
    d.text((62, 98), ruolo, font=font('figb', 22), fill=BN)
    b = b.rotate(2, resample=Image.BICUBIC, expand=False, center=(40 + w // 2, 40 + h // 2))
    im.alpha_composite(b, (xy[0] - 40, xy[1] - 40))

def testata(im, d, sezione, pagina, materia, titolo=None, dark=False):
    c = (255, 255, 255) if dark else BLU
    im.alpha_composite(logo('bianco' if dark else 'blu', 56), (80, 48))
    if not dark:
        d.line((80, 124, 1840, 124), fill=(226, 231, 240), width=2)
        d.line((80, 981, 1840, 981), fill=(226, 231, 240), width=2)
        spaziato(d, (80, 1004), materia.upper(), font('figb', 24), BLU, 4)
        t = f'Pagina {pagina}'; wt = larg_sp(d, t, font('figb', 24), 3)
        spaziato(d, (1840 - wt, 1004), t, font('figb', 24), BLU, 3)

def slide_base(dati, sezione, titolo, pagina, cam=True):
    im = Image.new('RGBA', (W, H), BIANCO + (255,)); d = ImageDraw.Draw(im)
    testata(im, d, sezione, pagina, dati.MATERIA)
    spaziato(d, (80, 148), sezione.upper(), font('figb', 26), BLU, 4)
    ft = font('bri', 66); righe = wrap(d, titolo, ft, 1260)
    y = 205
    for r in righe[:2]:
        d.text((80, y), r, font=ft, fill=BN); y += 78
    d.rectangle((80, y + 4, 165, y + 10), fill=BLU)
    if cam:
        ombra(im, (1428, 148, 1840, 457), 14, 20, (0, 12), 90)
        d = ImageDraw.Draw(im); d.rounded_rectangle((1428, 148, 1840, 457), 14, fill=(214, 221, 233))
        fascia_nome(im, dati.DOCENTE, dati.FASCIA)
    return im, y + 40

def misura_card(d, c, fnt, fb, maxw):
    lab, txt = c
    righe = wrap(d, f'{lab}: {txt}' if lab else txt, fnt, maxw - 64)
    return righe, len(righe) * 60 + 40

def slide_cards(dati, sezione, titolo, pagina, cards, att, cam=True, ymax=960):
    """cards: [(etichetta, testo)]; att: indice card accesa (o None)."""
    im, y0 = slide_base(dati, sezione, titolo, pagina, cam)
    d = ImageDraw.Draw(im); ft = font('fig', 40); fb = font('figb', 40); MW = 1305
    y = y0 + 10
    for i, c in enumerate(cards):
        righe, h = misura_card(d, c, ft, fb, MW)
        on = (i == att); tutte = (att == -1)
        ombra(im, (80, y, 80 + MW, y + h), 18, 14, (0, 6), 55 if on else 30)
        d = ImageDraw.Draw(im)
        d.rounded_rectangle((80, y, 80 + MW, y + h), 18, fill=BIANCO if (on or tutte) else CARD_OFF, outline=GIALLO if on else BORDO_OFF, width=6 if on else 2)
        if on: d.ellipse((98, y + 20, 118, y + 40), fill=GIALLO, outline=BN, width=2)
        tx = 130 if on else 98; ty = y + 20; col = BN if (on or tutte) else GRIGIO
        lab = c[0]
        for k, r in enumerate(righe):
            if k == 0 and lab:
                d.text((tx, ty), lab + ':', font=fb, fill=BLU if (on or tutte) else GRIGIO)
                d.text((tx + d.textlength(lab + ': ', font=fb), ty), r[len(lab) + 2:], font=ft, fill=col)
            else:
                d.text((tx, ty), r, font=ft, fill=col)
            ty += 60
        y += h + 18
    return im.convert('RGB')

def altezza_cards(dati, cards):
    d = ImageDraw.Draw(Image.new('RGB', (10, 10)))
    return [misura_card(d, c, font('fig', 40), font('figb', 40), 1305)[1] for c in cards]

# ---------------------------------------------------------------- schede blu scuro animate
_bg = None
def sfondo(fase=0.0):
    """Sfondo blu notte con aloni morbidi che si spostano lentamente (fase in secondi)."""
    global _bg
    if _bg is None:
        rnd = random.Random(7)
        big = Image.new('RGB', (W + 400, H + 300), (8, 16, 40)); d = ImageDraw.Draw(big)
        for _ in range(7):
            cx, cy, r = rnd.randint(0, W + 400), rnd.randint(0, H + 300), rnd.randint(260, 520)
            col = rnd.choice([(24, 70, 140), (18, 52, 110), (32, 96, 175), (20, 40, 100)])
            d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=col)
        big = big.filter(ImageFilter.GaussianBlur(160))
        _bg = big
    dx = int(200 + 150 * math.sin(fase / 7.0)); dy = int(150 + 100 * math.cos(fase / 9.0))
    return _bg.crop((dx, dy, dx + W, dy + H)).convert('RGBA')

def scheda(dati, fase, etichetta, titolo, sotto=None, righe=None, att=None, tcol=BIANCO, ft=118, nota=None, play=False, y0=200, fr=None):
    im = sfondo(fase); d = ImageDraw.Draw(im)
    im.alpha_composite(logo('bianco', 56), (80, 48))
    spaziato(d, (120, y0), etichetta.upper(), font('figb', 28), GIALLO, 6)
    fT = font('bri', ft); yy = y0 + 56
    for r in wrap(d, titolo, fT, 1500)[:3]:
        d.text((120, yy), r, font=fT, fill=tcol); yy += int(ft * 1.12)
    if sotto:
        fs = font('bri', 54)
        for r in wrap(d, sotto, fs, 1500)[:2]:
            d.text((120, yy + 6), r, font=fs, fill=(255, 214, 79)); yy += 64
    if righe:
        n = len(righe); fs_ = fr or (34 if n >= 6 else 38); lh = int(fs_ * 1.4)
        y = yy + 36
        for i, r in enumerate(righe):
            on = (att is not None and i == att); pas = (att is not None and i < att)
            f = font('figb' if on else 'figm', fs_); rr = wrap(d, r, f, 1450); h = len(rr) * lh + 20
            if on:
                d.rounded_rectangle((110, y, 1810, y + h), 16, fill=(18, 44, 98), outline=GIALLO, width=5)
                d.ellipse((130, y + h // 2 - 10, 150, y + h // 2 + 10), fill=GIALLO)
            else:
                d.rounded_rectangle((110, y, 1810, y + h), 16, fill=(14, 30, 70), outline=(40, 64, 112), width=2)
            for k, l in enumerate(rr):
                d.text((170, y + 10 + lh * k), l, font=f, fill=BIANCO if (on or pas or att is None) else (170, 184, 214))
            y += h + 12
    if nota:
        d.rounded_rectangle((120, 960, 1800, 1030), 16, fill=(16, 36, 84)); d.text((150, 972), nota, font=font('figm', 34), fill=(210, 222, 245))
    if play:
        cx, cy = 1560, 470
        d.ellipse((cx - 90, cy - 90, cx + 90, cy + 90), outline=(120, 200, 255), width=4)
        d.polygon([(cx - 26, cy - 40), (cx - 26, cy + 40), (cx + 44, cy)], fill=(120, 200, 255))
    return im.convert('RGB')
