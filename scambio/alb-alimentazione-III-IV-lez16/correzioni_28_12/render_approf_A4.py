#!/usr/bin/env python3 -I
"""Rifà la scena X_APPROF_A4 (lez16 Alimenti). Scrive frame raw RGB su stdout.
Uso: render_a4.py F_START F_END | ffmpeg -f rawvideo ...
Frame globali del video: ts = (frame-52880)/30 (scena parte a 1762.667 s)."""
import sys, math
from PIL import Image, ImageDraw, ImageFont

FD = "/tmp/claude-0/s/866124697466/work/main/kit/caratteri/"
def F(n, s): return ImageFont.truetype(FD + n, s)
BLUE = (0x20, 0x60, 0xAF); NAVY = (0x0B, 0x15, 0x30); YEL = (0xFF, 0xE6, 0x00)
W, H = 1920, 1080
OFF = 1.20          # tempo-scena in cui parte la voce A4_APPROF (misurato per correlazione)
def T(wav): return wav + OFF

# ---------- base ----------
def spaced(d, xy, txt, font, fill, sp):
    x, y = xy
    for ch in txt:
        d.text((x, y), ch, font=font, fill=fill)
        x += d.textlength(ch, font=font) + sp

base = Image.new("RGB", (W, H), "white")
bd = ImageDraw.Draw(base)
spaced(bd, (60, 33), "APPROFONDIMENTO", F("Figtree-Bold.ttf", 22), BLUE, 3.6)
bd.rectangle((60, 77, 1860, 78), fill=(0xC9, 0xCE, 0xD6))
spaced(bd, (60, 1036), "SCIENZA E CULTURA DELL'ALIMENTAZIONE", F("Figtree-Bold.ttf", 21), BLUE, 1.2)
pf = F("Figtree-Bold.ttf", 21)
bd.text((1860, 1046), "Pagina 27", font=pf, fill=BLUE, anchor="rm")
base_nohead = base.copy()
nd = ImageDraw.Draw(base_nohead)
nd.rectangle((0, 0, W, 90), fill="white")   # senza intestazione (ultimi frame)

def title_img(txt):
    im = Image.new("RGBA", (W, 130), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((60, 22), txt, font=F("BricolageGrotesque-ExtraBold.ttf", 54), fill=BLUE + (255,))
    return im
TIT1 = title_img("Che cosa raccontano le sigle sulle etichette?")
TIT2 = title_img("E il territorio?")

# ---------- schede ----------
CX, CW = 860, 1000
FR, FB = F("Figtree-Regular.ttf", 40), F("Figtree-Bold.ttf", 40)
def layout(segs, maxw):
    chars = [(ch, b) for t, b in segs for ch in t]
    words, cur = [], []
    for ch, b in chars:
        if ch == " ":
            if cur: words.append(cur); cur = []
        else: cur.append((ch, b))
    if cur: words.append(cur)
    def runs(w):
        out = []
        for ch, b in w:
            if out and out[-1][1] == b: out[-1] = (out[-1][0] + ch, b)
            else: out.append((ch, b))
        return out
    sp = FR.getlength(" ")
    lines, cur, curw = [], [], 0
    for w in words:
        r = runs(w); wl = sum((FB if b else FR).getlength(t) for t, b in r)
        if cur and curw + sp + wl > maxw:
            lines.append(cur); cur, curw = [], 0
        curw += (sp if cur else 0) + wl
        cur.append(r)
    lines.append(cur)
    return lines

def card_img(segs, hl):
    lines = layout(segs, CW - 100)
    lh = 54
    h = 40 + lh * len(lines)
    S = 2
    im = Image.new("RGBA", ((CW + 40) * S, (h + 40) * S), (0, 0, 0, 0))
    # ombra grigia morbida
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((20 * S, 26 * S, (20 + CW) * S, (26 + h) * S), 20 * S, fill=(90, 100, 120, 70))
    from PIL import ImageFilter
    sh = sh.filter(ImageFilter.GaussianBlur(9 * S))
    im = Image.alpha_composite(im, sh)
    d = ImageDraw.Draw(im)
    if hl:
        d.rounded_rectangle((20 * S, 20 * S, (20 + CW) * S, (20 + h) * S), 20 * S, fill=(0xF4, 0xF6, 0xFA, 255), outline=NAVY + (255,), width=3 * S)
        d.rounded_rectangle((23 * S, 23 * S, (17 + CW) * S, (17 + h) * S), 17 * S, outline=YEL + (255,), width=6 * S)
    else:
        d.rounded_rectangle((20 * S, 20 * S, (20 + CW) * S, (20 + h) * S), 20 * S, fill=(0xF4, 0xF6, 0xFA, 255), outline=(0xC8, 0xD2, 0xE3, 255), width=3 * S)
    im = im.resize((CW + 40, h + 40), Image.LANCZOS)
    d = ImageDraw.Draw(im)
    y = 20 + 20
    for ln in lines:
        x = 20 + 34 + (24 if hl else 0)
        for r in ln:
            for t, b in r:
                d.text((x, y), t, font=FB if b else FR, fill=NAVY + (255,))
                x += (FB if b else FR).getlength(t)
            x += FR.getlength(" ")
        y += lh
    if hl:
        d.ellipse((20 + 12, 20 + h / 2 - 9, 20 + 30, 20 + h / 2 + 9), fill=YEL + (255,), outline=NAVY + (255,), width=2)
    return im

# ---------- sigilli e icone ----------
def seal(txt, d, fill, edge, fs=44, lines=None):
    S = 3
    im = Image.new("RGBA", (d * S, d * S), (0, 0, 0, 0))
    dr = ImageDraw.Draw(im)
    dr.ellipse((4 * S, 4 * S, (d - 4) * S, (d - 4) * S), fill=fill, outline=edge, width=6 * S)
    dr.ellipse((16 * S, 16 * S, (d - 16) * S, (d - 16) * S), outline=edge, width=2 * S)
    im = im.resize((d, d), Image.LANCZOS)
    dr = ImageDraw.Draw(im)
    f = F("Figtree-ExtraBold.ttf", fs)
    parts = lines or [txt]
    tot = len(parts) * (fs + 2)
    y = d / 2 - tot / 2 + (fs + 2) / 2
    for p in parts:
        dr.text((d / 2, y), p, font=f, fill=NAVY, anchor="mm"); y += fs + 2
    return im

GRN = ((0xCD, 0xEF, 0xD9, 255), (0x2E, 0x9E, 0x62, 255))
LIL = ((0xE3, 0xD9, 0xF5, 255), (0x7A, 0x5B, 0xC2, 255))
PAG = ((0xFF, 0xF1, 0xB8, 255), (0xD9, 0xA8, 0x00, 255))
CEL = ((0xCF, 0xE6, 0xF7, 255), (0x2A, 0x7F, 0xC0, 255))
def icon(kind, size=190):
    S = 4; n = 300 * S
    im = Image.new("RGBA", (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    def e(b, **k): d.ellipse([c * S for c in b], **k)
    def rr(b, r, **k): d.rounded_rectangle([c * S for c in b], r * S, **k)
    def poly(p, **k): d.polygon([(x * S, y * S) for x, y in p], **k)
    def ln(p, w, c): d.line([(x * S, y * S) for x, y in p], fill=c, width=w * S)
    if kind == "paesaggio":
        rr((10, 10, 290, 290), 40, fill=(0xCF, 0xE6, 0xF7, 255), outline=(0x2A, 0x7F, 0xC0, 255), width=6 * S)
        e((190, 40, 250, 100), fill=(0xFF, 0xE6, 0x00, 255), outline=NAVY, width=3 * S)
        e((-60, 150, 190, 380), fill=(0xA8, 0xDC, 0x9A, 255), outline=NAVY, width=3 * S)
        e((100, 190, 380, 400), fill=(0x7C, 0xC4, 0x7E, 255), outline=NAVY, width=3 * S)
        m = Image.new("L", (n, n), 0); ImageDraw.Draw(m).rounded_rectangle((10 * S, 10 * S, 290 * S, 290 * S), 40 * S, fill=255)
        bg = Image.new("RGBA", (n, n), (0, 0, 0, 0)); bg.paste(im, (0, 0), m); im = bg
        d = ImageDraw.Draw(im); rr((10, 10, 290, 290), 40, outline=(0x2A, 0x7F, 0xC0, 255), width=6 * S)
    elif kind == "grano":
        gold = (0xF0, 0xC2, 0x4A, 255)
        ln([(150, 285), (150, 70)], 7, (0x8A, 0x6B, 0x1F, 255))
        for i in range(6):
            y = 70 + i * 34
            e((150 - 62, y - 10, 150 - 6, y + 30), fill=gold, outline=NAVY, width=3 * S) if False else None
            poly([(150, y + 20), (150 - 60, y - 14), (150 - 52, y + 22)], fill=gold, outline=NAVY)
            poly([(150, y + 20), (150 + 60, y - 14), (150 + 52, y + 22)], fill=gold, outline=NAVY)
        e((132, 22, 168, 96), fill=gold, outline=NAVY, width=3 * S)
    elif kind == "salume":
        rr((30, 100, 270, 220), 55, fill=(0xE8, 0x9A, 0x9A, 255), outline=NAVY, width=4 * S)
        for x in (95, 150, 205):
            ln([(x, 100), (x, 220)], 6, (0xC8, 0x6B, 0x6B, 255))
        for (x, y) in [(75, 140), (130, 170), (185, 140), (235, 170)]:
            e((x - 9, y - 9, x + 9, y + 9), fill=(0xFD, 0xE3, 0xE3, 255))
        ln([(40, 100), (20, 60), (50, 40)], 5, (0x8A, 0x6B, 0x1F, 255))
    elif kind == "olio":
        ln([(40, 250), (260, 60)], 8, (0x6B, 0x55, 0x2A, 255))
        for (x, y, a) in [(80, 205, 0), (130, 160, 1), (180, 118, 0), (230, 78, 1)]:
            s = -1 if a else 1
            poly([(x, y), (x + 45 * s, y - 55), (x + 70 * s, y - 30)], fill=(0x9D, 0xCF, 0x7F, 255), outline=NAVY)
        for (x, y) in [(110, 215), (205, 140)]:
            e((x - 22, y - 28, x + 22, y + 28), fill=(0x3E, 0x4A, 0x2B, 255), outline=NAVY, width=3 * S)
    elif kind == "uva":
        pur = (0xB7, 0x9B, 0xE0, 255)
        pts = [(100 + 50 * c + (25 if r % 2 else 0) + 25 * r * 0, 90 + 48 * r) for r in range(4) for c in range(4 - r)]
        pts = []
        for r in range(4):
            cnt = 4 - r
            for c in range(cnt):
                pts.append((150 + (c - (cnt - 1) / 2) * 56, 100 + r * 52))
        for (x, y) in pts:
            e((x - 28, y - 28, x + 28, y + 28), fill=pur, outline=NAVY, width=3 * S)
        ln([(150, 40), (150, 80)], 8, (0x6B, 0x55, 0x2A, 255))
        poly([(150, 50), (230, 20), (215, 80), (160, 70)], fill=(0x9D, 0xCF, 0x7F, 255), outline=NAVY)
    return im.resize((size, size), Image.LANCZOS)

# ---------- scheda: struttura dati ----------
# ogni elemento: dict(kind, img/imgs, pos, t_on, t_hl0, t_hl1, t_off)
def B(t, b=False): return (t, b)
SLOT = [330, 590, 850]   # centri verticali delle 3 righe

slides = []
def slide(t0, t1, title, cards):
    slides.append(dict(t0=t0, t1=t1, title=title, cards=cards))

slide(0, T(17.5), 1, [
    dict(segs=[B("DOP", 1), B(": denominazione di origine protetta")], on=3.45, h0=3.62, h1=8.3,
         vis=[("seal", "DOP", 170, GRN, 52, None)]),
    dict(segs=[B("IGP", 1), B(": indicazione geografica protetta")], on=8.6, h0=8.75, h1=12.9,
         vis=[("seal", "IGP", 170, GRN, 52, None)]),
    dict(segs=[B("STG", 1), B(": specialità tradizionale garantita")], on=13.0, h0=13.14, h1=17.3,
         vis=[("seal", "STG", 170, GRN, 52, None)]),
])
slide(T(17.5), T(32.9), 1, [
    dict(segs=[B("Per i vini: "), B("DOC", 1), B(", "), B("DOCG", 1), B(" e "), B("IGT", 1)], on=17.6, h0=17.72, h1=22.3,
         vis=[("seal", "DOC", 128, LIL, 36, None), ("seal", "DOCG", 128, LIL, 33, None), ("seal", "IGT", 128, LIL, 36, None)]),
    dict(segs=[B("PAT", 1), B(": prodotti agroalimentari tradizionali; "), B("presìdi Slow Food", 1)], on=22.5, h0=22.62, h1=27.1,
         vis=[("seal", "PAT", 150, PAG, 44, None), ("seal", "", 160, PAG, 30, ["Slow", "Food"])]),
    dict(segs=[B("De.Co.", 1), B(": denominazione comunale")], on=27.15, h0=27.27, h1=32.6,
         vis=[("seal", "De.Co.", 150, PAG, 38, None)]),
])
slide(T(32.9), T(40.0), 1, [
    dict(segs=[B("Sono i "), B("marchi di qualità", 1), B(" a cui dobbiamo sempre rivolgerci quando analizziamo un alimento")], on=33.0, h0=33.13, h1=39.6,
         vis=[("seal", "", 250, CEL, 34, ["MARCHI", "DI", "QUALITÀ"])], row=1),
])
slide(T(40.0), T(52.2), 2, [
    dict(segs=[B("Il "), B("paesaggio agricolo", 1), B(" italiano è molto vario")], on=41.3, h0=41.44, h1=44.7,
         vis=[("icon", "paesaggio", 230)]),
    dict(segs=[B("Cereali", 1), B(": Pianura Padana e Tavoliere delle Puglie")], on=44.7, h0=44.84, h1=48.5,
         vis=[("icon", "grano", 250)]),
    dict(segs=[B("Carni e salumi", 1), B(": tra Veneto ed Emilia-Romagna")], on=48.65, h0=48.81, h1=52.0,
         vis=[("icon", "salume", 250)]),
])
slide(T(52.2), T(66.3 - OFF), 2, [
    dict(segs=[B("Olio", 1), B(": diffuso in tutto il Mediterraneo, con oltre 500 varietà")], on=52.45, h0=52.59, h1=57.6,
         vis=[("icon", "olio", 250)], row=0),
    dict(segs=[B("Vini", 1), B(": prodotti in ogni regione, con 526 tipologie "), B("DOP", 1), B(" (denominazione di origine protetta) e "), B("IGP", 1), B(" (indicazione geografica protetta)")], on=57.75, h0=57.89, h1=66.0,
         vis=[("icon", "uva", 250)], row=1),
])

# prepara immagini
for s in slides:
    for i, c in enumerate(s["cards"]):
        c["img0"] = card_img(c["segs"], False)
        c["img1"] = card_img(c["segs"], True)
        row = c.get("row", i)
        c["cy"] = SLOT[row] if len(s["cards"]) == 3 or "row" not in c else SLOT[row] + (0)
        if len(s["cards"]) == 2:
            c["cy"] = [420, 720][i] if "row" in c and s["title"] == 2 else [420, 720][i]
        if len(s["cards"]) == 1:
            c["cy"] = 560
        vis = []
        for v in c["vis"]:
            if v[0] == "seal":
                _, txt, d, col, fs, lines = v
                vis.append(seal(txt, d, col[0], col[1], fs, lines))
            else:
                vis.append(icon(v[1], v[2]))
        c["visimgs"] = vis

def ease(x): x = max(0.0, min(1.0, x)); return 1 - (1 - x) ** 3
def back(x):
    x = max(0.0, min(1.0, x)); c1 = 1.70158; c3 = c1 + 1
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2

def paste_alpha(canvas, im, x, y, a):
    if a <= 0.003: return
    if a < 0.999:
        r, g, b, al = im.split()
        al = al.point(lambda v: int(v * a))
        im = Image.merge("RGBA", (r, g, b, al))
    canvas.paste(im, (int(x), int(y)), im)

def frame(ts):
    end_fade = 1 - ease((ts - 65.75) / 0.4)    # dissolvenza finale (come l'originale)
    cv = (base if ts < 66.0 else base_nohead).copy()
    # sfondo senza intestazione negli ultimissimi frame
    if ts >= 65.75:
        a = ease((ts - 65.75) / 0.4)
        mix = Image.blend(base, base_nohead, a)
        cv = mix
    cur = None
    for k, s in enumerate(slides):
        if s["t0"] - 0.0001 <= ts < s["t1"] + 0.4:
            fin = ease((ts - s["t0"]) / 0.4) if k > 0 else 1.0
            fout = 1 - ease((ts - s["t1"]) / 0.35) if k < len(slides) - 1 else 1.0
            sa = min(fin, fout) if k > 0 else fout
            # titolo
            ti = TIT1 if s["title"] == 1 else TIT2
            # il titolo non si ripete se la slide successiva ha lo stesso: tienilo pieno
            nxt = slides[k + 1] if k < len(slides) - 1 else None
            prv = slides[k - 1] if k > 0 else None
            ta = 1.0
            if k > 0 and prv["title"] == s["title"]: ta = 1.0
            elif k > 0: ta = fin
            if nxt and nxt["title"] != s["title"]: ta = min(ta, fout)
            if ts < s["t0"] and k > 0: ta = 0
            paste_alpha(cv, ti, 0, 74, ta * end_fade)
            for c in s["cards"]:
                on = T(c["on"])
                if ts < on - 0.001: continue
                ap = ease((ts - on) / 0.4)
                a = ap * (fout if ts >= s["t1"] else 1.0) * end_fade
                h0, h1 = T(c["h0"]), T(c["h1"])
                # evidenziazione
                hlv = ease((ts - h0) / 0.2) * (1 - ease((ts - h1) / 0.3))
                dim = 1.0 if (h0 <= ts < h1) or ts < h0 else 0.6
                if ts >= h1: dim = 0.62
                cy = c["cy"]; cw0 = c["img0"]; ch = cw0.size[1]
                y = cy - ch / 2 + (1 - ap) * 24
                x = CX - 20 + (1 - ap) * 30
                aa = a * dim
                paste_alpha(cv, c["img0"], x, y, aa * (1 - hlv))
                paste_alpha(cv, c["img1"], x, y, aa * hlv)
                # sigilli / icone
                vs = c["visimgs"]; n = len(vs)
                gap = 26
                tw = sum(v.size[0] for v in vs) + gap * (n - 1)
                px = 440 - tw / 2
                for j, v in enumerate(vs):
                    st = on + 0.15 * j
                    sc = back((ts - st) / 0.45)
                    if ts < st: sc = 0
                    if sc > 0.01:
                        w0, h0_ = v.size
                        vv = v if abs(sc - 1) < 0.01 else v.resize((max(2, int(w0 * sc)), max(2, int(h0_ * sc))), Image.LANCZOS)
                        paste_alpha(cv, vv, px + (w0 - vv.size[0]) / 2, cy - vv.size[1] / 2 - (h0_ - vv.size[1]) / 2 + 0 if False else cy - vv.size[1] / 2,
                                    min(1.0, a * 1.0 / max(ap, 0.001)) * (fout if ts >= s["t1"] else 1.0) * end_fade * dim if False else (fout if ts >= s["t1"] else 1.0) * end_fade * (1.0 if dim == 1.0 else 0.75))
                    px += v.size[0] + gap
    return cv

if __name__ == "__main__":
    f0, f1 = int(sys.argv[1]), int(sys.argv[2])
    if len(sys.argv) > 3 and sys.argv[3] == "png":
        for f in map(int, sys.argv[4:]):
            frame((f - 52880) / 30).save(f"/tmp/claude-0/s/866124697466/work/lez16_tools/p_{f}.png")
        sys.exit()
    out = sys.stdout.buffer
    for f in range(f0, f1):
        out.write(frame((f - 52880) / 30).tobytes())
