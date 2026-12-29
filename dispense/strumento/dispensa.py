#!/usr/bin/env python3
"""Impagina la dispensa A4 di una Parte di videolezione, dal video finale.

Uso:
  python3 dispensa.py --video V.mp4 --timeline timeline_Parte1.json \
      --materia "Economia e marketing delle aziende della moda" --titolo "Prodotto" \
      --out Economia_Prodotto_Parte1_dispensa.pdf [--mappe-out ..._MAPPE.pdf] [--lavoro DIR]

Una schermata per pagina, tutta larghezza (277x156 mm su A4 orizzontale), piè di pagina con
materia e «Pagina N», testo invisibile (OCR) sopra ogni schermata, indice cliccabile e segnalibri.
Nessun nome del docente, nessun numero di lezione.
"""
import difflib
import argparse, io, json, os, re, subprocess, sys, glob
import numpy as np
from PIL import Image
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

A4W, A4H = 297 * mm, 210 * mm
MARG = 10 * mm
SW = A4W - 2 * MARG          # larghezza schermata
CROP_BASSO = 60              # px tolti in basso: il piè di pagina del video, sostituito dal nostro
SH = SW * (1080 - CROP_BASSO) / 1920   # altezza schermata
JPG_W = 1920                 # risoluzione del video: non si ingrandisce (sarebbe solo più sfocato)
BLU, BLU_NOTTE = (0x20/255, 0x60/255, 0xAF/255), (0x0B/255, 0x15/255, 0x30/255)

SALTA = {"SIGLAFIN", "COMPITI_INTRO", "QV", "COVER", "D0"}
ALIAS = {"MAPF": "MAPFIN", "COMP": "COMPITI", "GL": "GLOSS", "RF": "RIPFIN", "SIGLAF": "SIGLAFIN", "CI": "COMPITI_INTRO", "VE": "QV"}   # QV = verifica finale: i quiz non vanno in dispensa
NOMI = {"T": "Titolo", "D": "Lezione", "A": "Approfondimento", "M": "Mappa", "R": "Ripasso", "Q": "Quiz"}
EPS_CAMBIO = 5.0     # differenza media (0-255) sulla fascia del titolo = cambio di slide
FONT_DIR_CAND = ["/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]


def sh(cmd):
    return subprocess.run(cmd, check=True, capture_output=True)


def estrai_1fps(video, d):
    os.makedirs(d, exist_ok=True)
    if not glob.glob(d + "/*.jpg"):
        sh(["ffmpeg", "-v", "error", "-i", video, "-vf", "fps=1,scale=1920:1080", "-q:v", "2", d + "/%05d.jpg"])
    return sorted(glob.glob(d + "/*.jpg"))


def banda_titolo(path):
    # fascia alta della schermata (titolo), senza il tondo del docente: serve a vedere i cambi di slide
    im = Image.open(path).convert("L").crop((0, 30, 1500, 190)).resize((150, 16))
    return np.asarray(im, dtype=np.float32)


def tipo(k):
    return k.rstrip("0123456789")


def trova_copertina(fs):
    """Timeline senza chiave COPERTINA: la prima schermata dopo la sigla con «VIDEOLEZIONE» (OCR)."""
    from rapidocr_onnxruntime import RapidOCR
    ocr = RapidOCR()
    for t in range(10, min(80, len(fs) - 1), 2):
        res, _ = ocr(np.asarray(Image.open(fs[t]).convert("RGB")))
        if res and any("VIDEOLEZIONE" in x[1].upper().replace(" ", "") for x in res):
            return t + 1.0
    return 20.0


def scheda_titolo(fs, i0, i1):
    """La scheda di titolo (blu scuro) tra i0 e i1: il secondo più scuro e fermo."""
    n = len(fs)
    def g(i):
        return np.asarray(Image.open(fs[min(max(i, 0), n - 1)]).convert("L").resize((96, 54)), dtype=np.float32)
    cand = []
    for i in range(i0, i1 + 1):
        m = float(g(i).mean())
        mov = float(np.abs(g(i) - g(i - 1)).mean() + np.abs(g(i) - g(i + 1)).mean())
        cand.append((m + 6 * mov, i))
    return min(cand)[1]


def stabile(fs, i0, i1):
    """Il secondo più fermo tra i0 e i1 (fuori dalle dissolvenze)."""
    n = len(fs)
    def g(i):
        return np.asarray(Image.open(fs[min(max(i, 0), n - 1)]).convert("L").resize((96, 54)), dtype=np.float32)
    best, bs = i0, 1e9
    for i in range(i0, i1 + 1):
        sc = float(np.abs(g(i) - g(i - 1)).mean() + np.abs(g(i) - g(i + 1)).mean())
        if sc < bs:
            best, bs = i, sc
    return best


def trova_crop(fs, ocr=None):
    """Altezza (px su 1080) a cui tagliare per togliere il piè di pagina del video («Pagina N»):
    si cerca, in basso, l'ultimo gruppo di righe con scritte."""
    tops = []
    for fr in (0.15, 0.3, 0.45, 0.6, 0.75, 0.9):
        a = np.asarray(Image.open(fs[int(len(fs) * fr)]).convert("L")).astype(int)
        diff = (np.abs(a[900:, :] - a[900:, 5:6]) > 10).sum(1)
        righe = np.where(diff > 15)[0]
        if len(righe) == 0:
            continue
        top = righe[-1]
        for y in righe[::-1][1:]:
            if top - y > 12:
                break
            top = y
        tops.append(900 + int(top))
    if not tops:
        return 1020
    return int(np.median(tops)) - 26


def normalizza_timeline(tl, n):
    """Accetta [chiave, inizio, durata] (Caputi) oppure [chiave, inizio, etichetta] (Mazzotti: la
    durata è fino al segmento dopo). Ritorna [(chiave, inizio, durata)]."""
    ris = []
    for q, e in enumerate(tl):
        k, st, x = e[0], float(e[1]), e[2] if len(e) > 2 else None
        if k.rstrip("0123456789") == "BR":      # stacchi di 1 s tra una scheda e l'altra: mai in dispensa
            continue
        k = ALIAS.get(k.rstrip("0123456789"), k) if k.rstrip("0123456789") in ALIAS else k
        if isinstance(x, (int, float)):
            dur = float(x)
        else:
            fine = float(tl[q + 1][1]) if q + 1 < len(tl) else float(n)
            dur = fine - st
        ris.append((k, st, dur))
    return ris


def contenuto(path):
    """Maschera piccola del contenuto (non sfondo) della parte sinistra, per vedere se sparisce roba."""
    im = np.asarray(Image.open(path).convert("L").crop((0, 200, COL_X, 1040)).resize((142, 84)), dtype=np.float32)
    bg = float(np.median(im))
    return np.abs(im - bg) > 25


def nitido(fs, tt, start):
    """Tra gli ultimi 4 fotogrammi di una schermata scarta quelli in dissolvenza (contrasto più basso)."""
    js = list(range(max(int(start), int(tt) - 3), int(tt) + 1))
    if len(js) < 2:
        return tt
    sd = {}
    for j in js:
        sd[j] = float(np.asarray(Image.open(fs[j]).convert("L").crop((0, 200, COL_X, 1040)).resize((192, 112)), dtype=np.float32).std())
    mx = max(sd.values())
    buoni = [j for j in js if sd[j] >= 0.93 * mx]
    return max(buoni)


def scegli(tl, fs, copertina=None):
    """Ritorna lista di (tempo_s, tipo, chiave) delle schermate da mettere in dispensa."""
    n = len(fs)
    tl = normalizza_timeline(tl, n)
    ban, con = {}, {}
    def b(i):
        if i not in ban:
            ban[i] = banda_titolo(fs[i])
        return ban[i]
    def c(i):
        if i not in con:
            con[i] = contenuto(fs[i])
        return con[i]
    def cambio_slide(i):
        if float(np.abs(b(i) - b(i - 1)).mean()) > EPS_CAMBIO:
            return True
        p = c(i - 1); tot = p.sum()
        return tot > 60 and (p & ~c(i)).sum() / tot > 0.3     # il contenuto di prima è sparito
    scelte = []
    ha_cop = any(k == "COPERTINA" for k, _, _ in tl)
    for k, s, dur in tl:
        if k in SALTA:
            continue
        t = tipo(k)
        a, z = int(s), min(int(s + dur), n - 1)
        da = a
        if k == "COPERTINA":
            scelte.append((a + 1.5, "C", k))    # copertina: prima che compaia l'elenco degli argomenti
            continue
        if k == "SIGLA" and ha_cop:
            continue
        if not ha_cop and (k in ("SIG", "SIGLA") or a == 0):   # primo pezzo: sigla, copertina, introduzione
            if copertina is None:
                continue
            scelte.append((copertina, "C", "COPERTINA"))
            da = int(copertina) + 4
            t = "D"
        elif t == "T":
            if dur <= 8:
                scelte.append((a + max(1.0, min(dur - 1.3, 4.0)), "T", k))
                continue
            scelte.append((None, "TI", k))     # scheda di titolo in dissolvenza: l'argomento si segna sulla prima pagina
            da = a + 4
            t = "D"
        if t == "Q":      # i quiz non si inseriscono (Sara, 28/12); se dopo la scheda c'è altro (mappe…) si scansiona
            if dur <= 8:
                continue
            da = a + 4
            t = "D"
        if k in ("MAPFIN",) or (t == "M" and dur < 90):   # mappa: ultima immagine intera
            scelte.append((max(a, z - 2), t, k)); continue
        # una schermata per slide (l'ultima prima del cambio)
        start = da
        for i in range(da + 1, z + 1):
            cambio = i == z or cambio_slide(i)
            if cambio:
                fine = i - 1 if i < z else z - 1
                tt = min(fine, i - 2 if i < z else z - 1)   # 1,2 s prima, fuori dalla dissolvenza
                if tt - start >= 3:
                    scelte.append((nitido(fs, max(tt, start), start), t if k not in ("GLOSS", "RIPFIN", "COMPITI", "QV") else k, k))
                    start = i
                elif i == z and not any(x[2] == k and x[0] is not None and x[0] >= start for x in scelte):
                    scelte.append((max(start, z - 2), t, k))
                else:
                    start = i if i < z else start
    # scarta doppioni quasi identici (si confronta solo la parte sinistra: il docente si muove)
    ris, prev = [], None
    for t, ty, k in scelte:
        if ty == "TI":
            ris.append((None, ty, k)); continue
        t = max(0, min(n - 1, t))
        im = np.asarray(Image.open(fs[int(t)]).convert("L").crop((0, 0, 1400, 1040)).resize((96, 54)), dtype=np.float32)
        if prev is not None and float(np.abs(im - prev).mean()) < 1.0:
            continue
        ris.append((t, ty, k)); prev = im
    return ris


COL_X = 1415   # la colonna destra (docente, fascia, parole chiave) comincia dopo questa x


def riquadro_docente(im):
    """Trova riquadro/tondo del docente + fascia gialla col nome: il primo blocco della colonna destra
    che contiene una grande fascia gialla. Se non c'è (altre schermate) non tocca niente."""
    a = np.asarray(im.convert("RGB")).astype(np.int16)
    reg = (np.abs(a[:, COL_X:] - 255).sum(2) > 12)[100:760]
    righe = np.where(reg.any(1))[0]
    if len(righe) == 0:
        return None
    blocchi, ini, prec = [], righe[0], righe[0]
    for y in righe[1:]:
        if y > prec + 14:
            blocchi.append((ini, prec)); ini = y
        prec = y
    blocchi.append((ini, prec))
    y0, y1 = blocchi[0]
    if y1 - y0 < 150:
        return None
    blk = a[100 + y0:100 + y1 + 1, COL_X:]
    gialli = ((blk[..., 0] > 225) & (blk[..., 1] > 195) & (blk[..., 2] < 90)).sum()
    if gialli < 3000:      # niente fascia gialla: non è il riquadro del docente
        return None
    return (COL_X, y0 + 100 - 8, 1920, y1 + 100 + 8)


def _lunghe(maschera, minimo=200):
    """Tratti orizzontali continui lunghi almeno `minimo` px: [(y, x0, x1)]."""
    out = []
    for y in np.where(maschera.sum(1) >= minimo)[0]:
        m = np.concatenate(([0], maschera[y].astype(np.int8), [0]))
        d = np.diff(m)
        for x0, x1 in zip(np.where(d == 1)[0], np.where(d == -1)[0]):
            if x1 - x0 >= minimo:
                out.append((int(y), int(x0), int(x1) - 1))
    return out


def card_accesa_come_le_altre(a):
    """a: array RGB float (intero fotogramma, fondo chiaro). La card «in corso» ha bordo blu scuro, alone
    giallo, pallino e fondo più bianco: la ridisegna identica alle altre (fondo e bordo grigi, niente pallino)."""
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    blu = (b - r > 45) & (r < 120) & (b > 100)
    blu[:200] = False
    tratti = _lunghe(blu, 200)
    # raggruppa i tratti per righe consecutive -> bordi orizzontali
    gruppi = []
    for y, x0, x1 in sorted(tratti):
        for gr in gruppi:
            if y - gr["y1"] <= 3 and abs(x0 - gr["x0"]) < 8 and abs(x1 - gr["x1"]) < 8:
                gr["y1"] = y; break
        else:
            gruppi.append({"y0": y, "y1": y, "x0": x0, "x1": x1})
    bg_card = np.array((248, 249, 252), np.float32); bordo = np.array((203, 210, 222), np.float32)
    usati = set()
    for i, t in enumerate(gruppi):
        for k, bo in enumerate(gruppi):
            if k <= i or i in usati or k in usati:
                continue
            if abs(t["x0"] - bo["x0"]) < 8 and abs(t["x1"] - bo["x1"]) < 8 and bo["y0"] - t["y1"] > 40:
                usati.update((i, k))
                x0, x1, y0, y1 = t["x0"], t["x1"], t["y0"], bo["y1"]
                # rettangolo «vero» della card (come le altre: un poco più grande del bordo blu)
                X0, X1, Y0, Y1 = x0 - 11, x1 + 11, y0 - 6, y1 + 6
                ya, yb, xa, xb = max(Y0 - 8, 0), min(Y1 + 9, a.shape[0]), max(X0 - 17, 0), min(X1 + 18, a.shape[1])
                sub = a[ya:yb, xa:xb]
                yy, xx = np.mgrid[ya:yb, xa:xb]
                testo = sub.max(2) < 200     # il testo e le sue sfumature scure restano
                dentro = (yy >= y0 + 3) & (yy <= y1 - 3) & (xx >= x0 + 3) & (xx <= x1 - 3)
                nuovo = np.full_like(sub, 255.0)
                interno = (yy >= Y0) & (yy <= Y1) & (xx >= X0) & (xx <= X1)
                nuovo[interno] = bg_card
                vecchio_testo = dentro & testo
                nuovo[vecchio_testo] = sub[vecchio_testo]
                # sfumature chiare del testo (antialias) dentro la card: mescolo con il fondo nuovo
                leggero = dentro & ~testo & (sub.min(2) < 238)
                nuovo[leggero] = np.minimum(sub[leggero], bg_card)
                sub[:] = nuovo
                from PIL import Image as _I, ImageDraw as _D
                tmp = _I.fromarray(np.clip(a[ya:yb, xa:xb], 0, 255).astype(np.uint8))
                _D.Draw(tmp).rounded_rectangle((X0 - xa, Y0 - ya, X1 - xa, Y1 - ya), radius=12, outline=(203, 210, 222), width=2)
                a[ya:yb, xa:xb] = np.asarray(tmp).astype(np.float32)
    return a


def _etichette(mask):
    from scipy import ndimage
    return ndimage.label(mask, structure=np.ones((3, 3)))


def card_uguali(im):
    """Tutte le card leggibili allo stesso modo: scurisce il testo grigio delle card attenuate (fondo chiaro)
    o schiarisce quello delle card attenuate (fondo scuro) e toglie il giallo dell'evidenziazione."""
    a = np.asarray(im).astype(np.float32)
    H, W = a.shape[:2]
    # il riquadro del docente si tratta prima (poi viene cancellato): lo escludiamo
    rq = riquadro_docente(im)
    reg = a[200:, :].copy()
    mx, mn = reg.max(2), reg.min(2)
    giallo = (reg[..., 0] > 200) & (reg[..., 1] > 170) & (reg[..., 2] < 140) & (mx - mn > 80)
    lum = reg.mean(2)
    chiaro = float(np.median(lum)) > 150
    out = reg.copy()
    if chiaro:
        full = np.asarray(im).astype(np.float32)
        full = card_accesa_come_le_altre(full)
        reg = full[200:, :].copy(); out = reg.copy(); mx, mn = reg.max(2), reg.min(2)
        giallo = (reg[..., 0] > 200) & (reg[..., 1] > 170) & (reg[..., 2] < 140) & (mx - mn > 80)
        grigio = (mx - mn < 30) & (mx < 225)
        v = reg[..., 0]
        scuro = v * (v / 225.0) ** 1.6
        for ch in range(3):
            out[..., ch] = np.where(grigio, scuro, reg[..., ch])
        fill = (203, 210, 222)
    else:
        w = np.clip((lum - 70) / 60.0, 0, 1) * 0.85          # schiarisce il testo attenuato
        for ch in range(3):
            out[..., ch] = reg[..., ch] + (255 - reg[..., ch]) * w
        fill = (70, 86, 124)
    if rq is not None:     # non toccare il riquadro del docente: sparisce comunque
        r0, r1 = max(rq[1] - 200, 0), max(rq[3] - 200, 0)
        out[r0:r1, rq[0]:] = reg[r0:r1, rq[0]:]
        giallo[r0:r1, rq[0]:] = False
    for ch, val in enumerate(fill):
        out[..., ch] = np.where(giallo, val, out[..., ch])
    a[200:, :] = out
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


def ocr_pagina(ocr, img):
    res, _ = ocr(np.asarray(img))
    return res or []


def titolo_scheda(righe):
    """Titolo dell'argomento: le righe di testo più alte (non l'etichetta piccola)."""
    h = lambda b: max(p[1] for p in b) - min(p[1] for p in b)
    righe = [x for x in righe if x[1].strip()]
    if not righe:
        return "Argomento"
    hm = max(h(x[0]) for x in righe)
    gr = [x for x in righe if h(x[0]) > hm * 0.6]
    gr.sort(key=lambda x: min(p[1] for p in x[0]))
    return " ".join(x[1].strip() for x in gr)


def testo_invisibile(c, righe, x0, y0, w, h, iw, ih):
    for box, txt, conf in righe:
        try:
            if float(conf) < 0.5 or not txt.strip():
                continue
        except Exception:
            pass
        xs = [p[0] for p in box]; ys = [p[1] for p in box]
        bx, bw = min(xs), max(xs) - min(xs)
        by, bh = min(ys), max(ys) - min(ys)
        fs = max(4, bh * h / ih * 0.8)
        px = x0 + bx * w / iw
        py = y0 + h - (by + bh * 0.85) * h / ih
        t = c.beginText()
        t.setTextRenderMode(3)
        t.setFont("Helvetica", fs)
        tw = pdfmetrics.stringWidth(txt, "Helvetica", fs)
        t.setHorizScale(100 * (bw * w / iw) / tw if tw else 100)
        t.setTextOrigin(px, py)
        try:
            t.textOut(txt.replace("’", "'"))
        except Exception:
            t.textOut(txt.encode("latin-1", "replace").decode("latin-1"))
        c.drawText(t)


def piede(c, materia, n):
    c.setFillColorRGB(*BLU_NOTTE)
    c.setFont("Helvetica-Bold", 8)
    y = MARG + 2 * mm
    c.drawString(MARG, y, materia.upper())
    c.drawRightString(A4W - MARG, y, "Pagina %d" % n)


def frame_alta(video, t, dest):
    sh(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", video, "-frames:v", "1", dest])
    return Image.open(dest).convert("RGB")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--video", required=True); ap.add_argument("--timeline", required=True)
    ap.add_argument("--materia", required=True); ap.add_argument("--titolo", required=True)
    ap.add_argument("--out", required=True); ap.add_argument("--lavoro", default="lavoro_dispensa")
    ap.add_argument("--scheda", help="scheda_pubblicazione_ParteN.json: titoli esatti degli argomenti")
    ap.add_argument("--mappe-out", help="PDF delle mappe (copertina MAPPE, indice, una mappa per pagina)")
    ap.add_argument("--togli-docente", default=None,
                    help="x0,y0,x1,y1 (px a 1920x1080); se manca lo trova da sola (tondo o 4:3 + fascia)")
    ap.add_argument("--solo-elenco", action="store_true", help="scrive solo l'elenco delle schermate")
    a = ap.parse_args()
    a.togli_docente = tuple(int(v) for v in a.togli_docente.split(",")) if a.togli_docente else None

    tl = json.load(open(a.timeline))
    fs = estrai_1fps(a.video, a.lavoro + "/f1")
    cop = None
    if not any(e[0] == "COPERTINA" for e in tl):
        cop = trova_copertina(fs)
        print("copertina a", cop)
    sc = scegli(tl, fs, cop)
    json.dump(sc, open(a.lavoro + "/schermate.json", "w"))
    print("schermate scelte:", len(sc))
    if a.solo_elenco:
        return

    from rapidocr_onnxruntime import RapidOCR
    ocr = RapidOCR()
    global CROP_BASSO, SH
    CROP_BASSO = 1080 - trova_crop(fs, ocr)
    SH = SW * (1080 - CROP_BASSO) / 1920
    print("taglio in basso:", CROP_BASSO, "px")
    # argomenti: titolo di ogni sezione T -> pagina
    pagine = []   # (img, righe_ocr, tipo, chiave)
    os.makedirs(a.lavoro + "/hi", exist_ok=True)
    from PIL import ImageDraw
    def da_scartare(testo):
        t = testo.replace("’", "'")
        return (("domande" in t and ("80%" in t or "80 %" in t)) or "verifica finale" in t
                or "tutti i contenuti riprodotti" in t or t.strip().startswith("grazie") or " grazie " in " " + t[:25] + " ")
    def prepara(raw, ty, normalizza):
        im = raw.copy()
        if normalizza and ty not in ("C", "T", "M"):
            im = card_uguali(im)
        if ty not in ("C", "T", "M"):
            rq = a.togli_docente or riquadro_docente(im)   # niente riquadro del docente né fascia col nome
            if rq:
                ImageDraw.Draw(im).rectangle(rq, fill=(255, 255, 255))
        im = im.crop((0, 0, im.width, round(im.height * (1080 - CROP_BASSO) / 1080)))
        if im.width > JPG_W:
            im = im.resize((JPG_W, round(JPG_W * im.height / im.width)), Image.LANCZOS)
        return im
    ancora = False
    for t, ty, k in sc:
        if ty == "TI":
            ancora = True; continue
        raw = frame_alta(a.video, t, "%s/hi/%07.2f.png" % (a.lavoro, t))
        im = prepara(raw, ty, True)
        righe = ocr_pagina(ocr, im)
        testo = " ".join(x[1] for x in righe).lower()
        if ty not in ("C", "T") and da_scartare(testo):
            print("   scartata (quiz/verifica/grazie):", k, t); continue
        if ty != "M" and ("concetto centrale" in testo or "mappa del professore" in testo or "mappa della lezione" in testo):     # mappa riconosciuta dalla legenda
            ty = "M"
            im = prepara(raw, ty, False); righe = ocr_pagina(ocr, im)
        norm = re.sub(r"[^a-z0-9]", "", testo)
        if pagine and ty not in ("T", "C") and norm and difflib.SequenceMatcher(None, norm, pagine[-1][4]).ratio() >= 0.93:
            print("   doppione:", k, t); continue
        if ancora and ty not in ("T", "C"):
            ty_ancora, ancora = True, False
        else:
            ty_ancora = False
        pagine.append((im, righe, ty, k, norm, ty_ancora))
        print("  ", k, t, ty, len(righe), "righe", flush=True)

    # mappe costruite ramo per ramo: di una serie di fotogrammi consecutivi della stessa mappa tengo la più completa
    pulite = []
    for p_ in pagine:
        if pulite and p_[2] == "M" and pulite[-1][2] == "M" and p_[3] == pulite[-1][3]:
            if len(p_[1]) >= len(pulite[-1][1]):
                pulite[-1] = p_
            continue
        pulite.append(p_)
    pagine = pulite

    # indice: i titoli degli argomenti sono le schede T (testo OCR della scheda)
    arg = []
    for i, (im, r, ty, k, _n, anc) in enumerate(pagine):
        if ty == "T" or anc:
            arg.append((i, titolo_scheda(r)))

    if a.scheda:
        tit = [x["titolo"] for x in json.load(open(a.scheda))["argomenti"]]
        if len(tit) == len(arg):
            arg = [(i, tit[j]) for j, (i, _) in enumerate(arg)]
    titolo_di = dict(arg)

    # le mappe vanno in un PDF a parte; la dispensa ha tutto il resto
    corrente, voci_mappe, mappe = "", [], []
    dispensa = []
    for i, p in enumerate(pagine):
        ty, k = p[2], p[3]
        if ty == "T" or p[5]:
            corrente = titolo_di.get(i, "")
        if ty == "M" or k == "MAPFIN":
            mappe.append(p)
            voci_mappe.append(("Mappa della lezione" if k == "MAPFIN" else corrente, len(mappe) - 1))
        else:
            dispensa.append(p)
    pos_disp = {id(p): max(n - 1, 0) for n, p in enumerate(dispensa)}   # posizione nel corpo (la copertina è la 0)
    voci_disp = [(titolo_di[i], pos_disp[id(pagine[i])]) for i, _ in arg if id(pagine[i]) in pos_disp]

    if len(mappe) == 1:
        voci_mappe = [("Mappa della lezione", 0)]
    cop = pagine[0]
    scrivi(a.out, a, cop, dispensa[1:], "Argomenti", voci_disp, None)
    if a.mappe_out:
        scrivi(a.mappe_out, a, cop, mappe, "Mappe", [(t, n) for t, n in voci_mappe], "MAPPE")


def scrivi(out, a, cop, corpo, nome_indice, voci, etichetta):
    c = canvas.Canvas(out, pagesize=(A4W, A4H))
    c.setTitle("%s · %s%s" % (a.materia, a.titolo, " · MAPPE" if etichetta else ""))
    c.setAuthor("Centro Studi Telesio"); c.setSubject(a.materia)

    def schermata(p, num):
        im, righe = p[0], p[1]
        x0, y0 = MARG, (A4H - SH) / 2 + 4 * mm
        buf = io.BytesIO(); im.save(buf, "JPEG", quality=95, optimize=True, subsampling=0); buf.seek(0)
        c.drawImage(ImageReader(buf), x0, y0, SW, SH)
        c.saveState()
        testo_invisibile(c, righe, x0, y0, SW, SH, im.width, im.height)
        c.restoreState()
        piede(c, a.materia, num)
        return x0, y0

    x0, y0 = schermata(cop, 1)
    if etichetta:   # scritta «MAPPE» in basso a sinistra sulla copertina (giallo su fondo scuro, blu su chiaro)
        scuro = float(np.asarray(cop[0].convert("L").resize((32, 18))).mean()) < 120
        c.setFillColorRGB(*((1, 0.9, 0) if scuro else BLU)); c.setFont("Helvetica-Bold", 36)
        c.drawString(x0 + 12 * mm, y0 + 12 * mm, etichetta)
    c.bookmarkPage("p1"); c.addOutlineEntry("Copertina", "p1", 0)
    c.showPage()
    c.setFillColorRGB(*BLU); c.setFont("Helvetica-Bold", 30)
    c.drawString(MARG, A4H - MARG - 12 * mm, nome_indice)
    c.setStrokeColorRGB(1, 0.9, 0); c.setLineWidth(2.5)
    c.line(MARG, A4H - MARG - 17 * mm, MARG + 40 * mm, A4H - MARG - 17 * mm)
    y = A4H - MARG - 36 * mm
    for j, (txt, pos) in enumerate(voci):
        num = pos + 2      # copertina = 1, indice = 2, poi le pagine del corpo
        c.setFillColorRGB(*BLU); c.setFont("Helvetica-Bold", 16)
        c.drawString(MARG, y, "%d" % (j + 1))
        c.setFillColorRGB(*BLU_NOTTE); c.setFont("Helvetica", 16)
        c.drawString(MARG + 10 * mm, y, txt)
        c.setFont("Helvetica-Bold", 16)
        c.drawRightString(A4W - MARG, y, "pagina %d" % num)
        c.linkRect("", "voce%d" % j, (MARG, y - 3 * mm, A4W - MARG, y + 7 * mm), relative=0)
        c.setStrokeColorRGB(0.85, 0.88, 0.93); c.setLineWidth(0.5)
        c.line(MARG, y - 4 * mm, A4W - MARG, y - 4 * mm)
        y -= 14 * mm
    piede(c, a.materia, 2)
    c.bookmarkPage("p2"); c.addOutlineEntry(nome_indice, "p2", 0)
    c.showPage()
    ancore = {pos: j for j, (_, pos) in enumerate(voci)}
    for q, p in enumerate(corpo):
        pos = q   # posizione 0-based nel corpo
        if pos in ancore:
            j = ancore[pos]
            c.bookmarkPage("voce%d" % j); c.addOutlineEntry(voci[j][0], "voce%d" % j, 0)
        schermata(p, q + 3)
        c.showPage()
    c.save()
    print("scritto", out, os.path.getsize(out) // 1024, "KB,", len(corpo) + 2, "pagine")


if __name__ == "__main__":
    main()
