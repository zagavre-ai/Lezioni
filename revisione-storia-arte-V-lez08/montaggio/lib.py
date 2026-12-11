"""Libreria grafica Telesio (modello approvato): slide bianche, schede blu scuro, riquadro docente."""
import os, math, textwrap
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops

W, H = 1920, 1080
NOTTE = (11, 21, 48); BLU = (32, 96, 175); GIALLO = (255, 230, 0); BIANCO = (255, 255, 255)
GRIGIO = (229, 231, 235); GRIGIO_T = (96, 104, 122)
F = '/tmp/w/fonts/'
MATERIA = "STORIA DELL'ARTE V"
DOC = ("Giorgio Mazzotti", "PROF. DI STORIA DELL'ARTE")
_cache = {}

def font(nome, size):
    k = (nome, size)
    if k not in _cache:
        f = {'brico': 'BricolageGrotesque-ExtraBold.ttf', 'fig': 'Figtree-Regular.ttf', 'figb': 'Figtree-Bold.ttf',
             'figs': 'Figtree-SemiBold.ttf', 'figx': 'Figtree-ExtraBold.ttf', 'figm': 'Figtree-Medium.ttf'}[nome]
        _cache[k] = ImageFont.truetype(F + f, size)
    return _cache[k]

def tw(d, t, f, sp=0):
    return d.textlength(t, font=f) + sp * max(0, len(t) - 1)

def text_sp(d, xy, t, f, fill, sp=0):
    x, y = xy
    if sp == 0:
        d.text((x, y), t, font=f, fill=fill); return
    for ch in t:
        d.text((x, y), ch, font=f, fill=fill); x += d.textlength(ch, font=f) + sp

def wrap(d, t, f, maxw):
    """a capo per parole; restituisce righe"""
    out = []; cur = ''
    for w in t.split(' '):
        p = (cur + ' ' + w).strip()
        if d.textlength(p, font=f) <= maxw: cur = p
        else:
            if cur: out.append(cur)
            cur = w
    if cur: out.append(cur)
    return out

def shadow(im, box, r=18, blur=22, off=(0, 10), alpha=60, col=(60, 70, 95)):
    sh = Image.new('RGBA', im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(sh)
    x0, y0, x1, y1 = box
    d.rounded_rectangle((x0 + off[0], y0 + off[1], x1 + off[0], y1 + off[1]), r, fill=col + (alpha,))
    sh = sh.filter(ImageFilter.GaussianBlur(blur))
    im.alpha_composite(sh)

_logo = {}
def logo(white=False, w=170):
    k = (white, w)
    if k not in _logo:
        im = Image.open('/tmp/w/logo.png').convert('RGBA')
        im = im.resize((w, int(im.height * w / im.width)), Image.LANCZOS)
        if white:
            a = im.split()[3]; im = Image.new('RGBA', im.size, (255, 255, 255, 0)); im.putalpha(a)
            im = Image.merge('RGBA', (Image.new('L', im.size, 255),) * 3 + (a,))
        _logo[k] = im
    return _logo[k]

# ---------------------------------------------------------------- slide
def base_slide(kicker, title, pagina, docente=True, title_size=64):
    im = Image.new('RGBA', (W, H), (255, 255, 255, 255)); d = ImageDraw.Draw(im)
    im.alpha_composite(logo(), (80, 46))
    d.line((80, 124, 1840, 124), fill=GRIGIO, width=2)
    d.line((80, 981, 1840, 981), fill=GRIGIO, width=2)
    text_sp(d, (80, 1000), MATERIA, font('figb', 21), BLU, sp=2.6)
    pg = f'Pagina {pagina}'
    text_sp(d, (1840 - tw(d, pg, font('figb', 21), 2.6), 1000), pg, font('figb', 21), BLU, sp=2.6)
    if kicker:
        text_sp(d, (80, 146), kicker.upper(), font('figb', 22), BLU, sp=3.2)
    f = font('brico', title_size); maxw = 1290
    righe = wrap(d, title, f, maxw)
    y = 180
    for r in righe:
        d.text((80, y), r, font=f, fill=NOTTE); y += int(title_size * 1.08)
    d.rounded_rectangle((80, y + 6, 165, y + 12), 3, fill=BLU)
    return im, y + 30   # y utile dove iniziare il contenuto

def docente_box(im, parole=None, cam=True):
    """riquadro 4:3 412x309 a (1428,148), ombra grigia, fascia gialla; parole chiave sotto la fascia"""
    d = ImageDraw.Draw(im)
    box = (1428, 148, 1428 + 412, 148 + 309)
    shadow(im, box, r=16, blur=18, off=(0, 12), alpha=85)
    if not cam:
        d.rounded_rectangle(box, 16, fill=(244, 246, 250))
    # fascia gialla leggermente ruotata
    band = Image.new('RGBA', (460, 150), (0, 0, 0, 0)); bd = ImageDraw.Draw(band)
    bd.rounded_rectangle((16, 16, 16 + 412, 16 + 104), 8, fill=GIALLO)
    bd.text((38, 28), DOC[0], font=font('brico', 36), fill=NOTTE)
    text_sp(bd, (40, 78), DOC[1], font('figb', 21), NOTTE, sp=1.0)
    sh = Image.new('RGBA', band.size, (0, 0, 0, 0)); sd = ImageDraw.Draw(sh)
    sd.rounded_rectangle((16, 24, 428, 130), 8, fill=(60, 70, 95, 90)); sh = sh.filter(ImageFilter.GaussianBlur(9))
    band = Image.alpha_composite(sh, band).rotate(2, resample=Image.BICUBIC, expand=False)
    im.alpha_composite(band, (1412, 462))
    if parole:
        d = ImageDraw.Draw(im)
        y = 650
        text_sp(d, (1428, y), 'PAROLE CHIAVE', font('figb', 21), BLU, sp=3)
        y += 44
        for p in parole[:5]:
            d.ellipse((1430, y + 13, 1444, y + 27), fill=GIALLO, outline=NOTTE, width=2)
            d.text((1460, y), p, font=font('figs', 30), fill=NOTTE); y += 46

def card(im, x, y, w, parti, size=40, attiva=False, tenue=False, pad=26):
    """parti = [(testo, grassetto)]; ritorna altezza. Card alta quanto il testo."""
    d = ImageDraw.Draw(im)
    fr = font('fig', size); fb = font('figb', size)
    # tokenizza parole con stile
    toks = []
    for t, b in parti:
        for wd in t.split(' '):
            if wd: toks.append((wd, b))
    innerw = w - 2 * pad - (30 if attiva or True else 0)
    righe = []; cur = []; curw = 0; sp = d.textlength(' ', font=fr)
    for wd, b in toks:
        ww = d.textlength(wd, font=fb if b else fr)
        if cur and curw + sp + ww > innerw:
            righe.append(cur); cur = []; curw = 0
        curw += (sp if cur else 0) + ww; cur.append((wd, b))
    if cur: righe.append(cur)
    lh = int(size * 1.36)
    hh = len(righe) * lh + 2 * pad - 6
    shadow(im, (x, y, x + w, y + hh), r=20, blur=16, off=(0, 8), alpha=50 if not tenue else 28)
    d = ImageDraw.Draw(im)
    col = (255, 255, 255)
    d.rounded_rectangle((x, y, x + w, y + hh), 20, fill=col, outline=GIALLO if attiva else GRIGIO, width=6 if attiva else 2)
    tcol = NOTTE if not tenue else (112, 120, 138)
    if attiva:
        d.ellipse((x + 18, y + 24, x + 34, y + 40), fill=GIALLO, outline=NOTTE, width=2)
    yy = y + pad - 6; xx0 = x + pad + 26
    for r in righe:
        xx = xx0
        for wd, b in r:
            f = fb if b else fr
            d.text((xx, yy), wd, font=f, fill=tcol); xx += d.textlength(wd + ' ', font=f)
        yy += lh
    return hh

def layout_cards(parag, w=1290, y0=310, ymax=960, size=40, gap=26):
    """prova size 40 -> 36 -> 34 finche' entra; restituisce (size, altezze)"""
    tmp = Image.new('RGBA', (10, 10));
    for s in (size, 38, 36, 34, 32):
        hs = [card(Image.new('RGBA', (W, H)), 80, 0, w, p, s) for p in parag]
        if sum(hs) + gap * (len(hs) - 1) <= ymax - y0: return s, hs
    return s, hs

def slide_testo(kicker, title, parag, attiva, pagina, parole=None, size=40):
    """parag = lista di parti [(testo, bold)], attiva = indice o None"""
    im, yc = base_slide(kicker, title, pagina)
    y = max(yc, 300)
    s, hs = layout_cards(parag, y0=y, size=size)
    for i, p in enumerate(parag):
        h = card(im, 80, y, 1290, p, s, attiva=(i == attiva), tenue=(attiva is not None and i != attiva))
        y += h + 26
    docente_box(im, parole)
    return im

def slide_immagini(kicker, title, pagina, immagini, didascalie, parole=None, area=(80, 290, 1370, 960)):
    """immagini = lista di PIL.Image; disposte affiancate nell'area, con didascalia sotto"""
    im, yc = base_slide(kicker, title, pagina)
    d = ImageDraw.Draw(im)
    x0, y0, x1, y1 = area; y0 = max(y0, yc)
    n = len(immagini); gap = 40
    capH = 64
    avail_h = y1 - y0 - capH
    # larghezza totale se tutte alte avail_h
    ws = [im_.width * avail_h / im_.height for im_ in immagini]
    scale = min(1.0, (x1 - x0 - gap * (n - 1)) / sum(ws))
    hh = avail_h * scale
    ws = [w * scale for w in ws]
    tot = sum(ws) + gap * (n - 1)
    x = x0 + ((x1 - x0) - tot) / 2
    for i, im_ in enumerate(immagini):
        w = int(ws[i]); h = int(hh)
        r = im_.convert('RGB').resize((w, h), Image.LANCZOS)
        shadow(im, (int(x), y0, int(x) + w, y0 + h), r=8, blur=14, off=(0, 8), alpha=70)
        im.alpha_composite(r.convert('RGBA'), (int(x), y0))
        d = ImageDraw.Draw(im)
        cap = didascalie[i]
        f = font('figs', 26)
        lines = wrap(d, cap, f, max(w, 380))
        yy = y0 + h + 12
        for ln in lines[:2]:
            lw = d.textlength(ln, font=f)
            d.text((int(x) + w / 2 - lw / 2, yy), ln, font=f, fill=NOTTE); yy += 32
        x += w + gap
    docente_box(im, parole)
    return im

# ---------------------------------------------------------------- schede blu
def sfondo_blu(t=0.0):
    """fondo blu notte con aloni (statico per t; per l'animazione si usa bg.mp4)"""
    im = Image.new('RGBA', (W, H), NOTTE + (255,))
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    d.ellipse((1100, -300, 2300, 700), fill=(32, 96, 175, 120))
    d.ellipse((-400, 500, 700, 1400), fill=(32, 96, 175, 90))
    ov = ov.filter(ImageFilter.GaussianBlur(120))
    im.alpha_composite(ov)
    return im

def scheda(titolo, etichetta=None, righe=None, accese=0, trasp=False, size=46, titolo_size=88):
    """scheda blu a tutto schermo (RGBA; con trasp=True il fondo e' trasparente per sovrapporlo all'animato)"""
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0) if trasp else NOTTE + (255,))
    if not trasp: im = sfondo_blu()
    d = ImageDraw.Draw(im)
    im.alpha_composite(logo(True, 200), (90, 60))
    y = 170
    if etichetta:
        text_sp(d, (110, y), etichetta.upper(), font('figb', 28), GIALLO, sp=5); y += 56
    f = font('brico', titolo_size)
    for r in wrap(d, titolo, f, 1700):
        d.text((110, y), r, font=f, fill=BIANCO); y += int(titolo_size * 1.1)
    d.rounded_rectangle((110, y + 10, 230, y + 18), 4, fill=GIALLO)
    y += 60
    if righe:
        fr = font('fig', size)
        lh = int(size * 1.4)
        for i, r in enumerate(righe):
            acc = i < accese; cur = (i == accese - 1)
            col = BIANCO if acc else (120, 140, 180)
            lines = wrap(d, r, fr, 1620)
            if cur:
                hh = len(lines) * lh + 18
                d.rounded_rectangle((100, y - 6, 1830, y - 6 + hh), 16, outline=GIALLO, width=5)
            d.ellipse((128, y + size * 0.42, 128 + 20, y + size * 0.42 + 20), fill=GIALLO if acc else (70, 90, 135))
            for ln in lines:
                d.text((170, y), ln, font=fr, fill=col); y += lh
            y += 22
    return im

def put_logo_blue_footer(im):
    pass
