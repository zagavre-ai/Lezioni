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
import argparse, io, json, os, subprocess, sys, glob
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

SALTA = {"SIGLA", "SIGLAFIN", "COMPITI_INTRO", "QV"}   # QV = verifica finale: i quiz non vanno in dispensa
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


def scegli(tl, fs):
    """Ritorna lista di (tempo_s, tipo, chiave) delle schermate da mettere in dispensa."""
    n = len(fs)
    ban = {}
    def b(i):
        if i not in ban:
            ban[i] = banda_titolo(fs[i])
        return ban[i]
    scelte = []
    for k, s, dur in tl:
        if k in SALTA:
            continue
        t = tipo(k)
        a, z = int(s), min(int(s + dur), n - 1)
        if k == "COPERTINA":
            scelte.append((a + 1.5, "C", k))    # copertina: prima che compaia l'elenco degli argomenti
            continue
        if t == "T":
            scelte.append((a + 2, "T", k)); continue
        if t == "Q":
            continue    # i quiz non si inseriscono (Sara, 28/12)
        if k in ("MAPFIN",) or t == "M":
            scelte.append((max(a, z - 2), t, k)); continue
        # D, A, R, GLOSS, RIPFIN, COMPITI, QV: una schermata per slide (l'ultima prima del cambio)
        start = a
        for i in range(a + 1, z + 1):
            cambio = i == z or float(np.abs(b(i) - b(i - 1)).mean()) > EPS_CAMBIO
            if cambio:
                fine = i - 1 if i < z else z - 1
                tt = min(fine, i - 2 if i < z else z - 1)   # 1,2 s prima, fuori dalla dissolvenza
                if tt - start >= 3:
                    scelte.append((max(tt, start), t if k not in ("GLOSS", "RIPFIN", "COMPITI", "QV") else k, k))
                    start = i
                elif i == z and not any(x[2] == k and x[0] >= start for x in scelte):
                    scelte.append((max(start, z - 2), t, k))
                else:
                    start = i if i < z else start
    # scarta doppioni quasi identici
    ris, prev = [], None
    for t, ty, k in scelte:
        t = max(0, min(n - 1, t))
        im = np.asarray(Image.open(fs[int(t)]).convert("L").resize((96, 54)), dtype=np.float32)
        if prev is not None and float(np.abs(im - prev).mean()) < 1.0:
            continue
        ris.append((t, ty, k)); prev = im
    return ris


def card_uguali(im):
    """Tutte le card leggibili allo stesso modo: scurisce il testo grigio delle card attenuate e
    toglie il giallo dell'evidenziazione (bordo e pallino). Solo la colonna sinistra, sotto il titolo."""
    a = np.asarray(im).astype(np.float32)
    x1 = 1450
    reg = a[200:, :x1]
    mx, mn = reg.max(2), reg.min(2)
    giallo = (reg[..., 0] > 200) & (reg[..., 1] > 170) & (reg[..., 2] < 140) & (mx - mn > 80)
    grigio = (mx - mn < 30) & (mx < 225)
    v = reg[..., 0]
    scuro = v * (v / 225.0) ** 1.6
    out = reg.copy()
    for ch in range(3):
        out[..., ch] = np.where(grigio, scuro, reg[..., ch])
    # bordo e pallino gialli -> grigio chiaro delle altre card
    for ch, val in enumerate((203, 210, 222)):
        out[..., ch] = np.where(giallo, val, out[..., ch])
    a[200:, :x1] = out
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
    ap.add_argument("--togli-docente", default="1450,120,1920,585",
                    help="x0,y0,x1,y1 (px a 1920x1080) del riquadro del docente + fascia; Caputi (tondo) è il predefinito")
    ap.add_argument("--solo-elenco", action="store_true", help="scrive solo l'elenco delle schermate")
    a = ap.parse_args()
    a.togli_docente = tuple(int(v) for v in a.togli_docente.split(","))

    tl = json.load(open(a.timeline))
    fs = estrai_1fps(a.video, a.lavoro + "/f1")
    sc = scegli(tl, fs)
    json.dump(sc, open(a.lavoro + "/schermate.json", "w"))
    print("schermate scelte:", len(sc))
    if a.solo_elenco:
        return

    from rapidocr_onnxruntime import RapidOCR
    ocr = RapidOCR()
    # argomenti: titolo di ogni sezione T -> pagina
    pagine = []   # (img, righe_ocr, tipo, chiave)
    os.makedirs(a.lavoro + "/hi", exist_ok=True)
    for t, ty, k in sc:
        im = frame_alta(a.video, t, "%s/hi/%07.2f.png" % (a.lavoro, t))
        if ty == "D":
            im = card_uguali(im)
        if ty == "D":   # niente riquadro del docente né fascia col nome (richiesta di Sara, 28/12)
            from PIL import ImageDraw
            ImageDraw.Draw(im).rectangle(a.togli_docente, fill=(255, 255, 255))
        im = im.crop((0, 0, im.width, round(im.height * (1080 - CROP_BASSO) / 1080)))
        if im.width > JPG_W:
            im = im.resize((JPG_W, round(JPG_W * im.height / im.width)), Image.LANCZOS)
        pagine.append((im, ocr_pagina(ocr, im), ty, k))
        print("  ", k, t, len(pagine[-1][1]), "righe", flush=True)

    # indice: i titoli degli argomenti sono le schede T (testo OCR della scheda)
    arg = []
    for i, (im, r, ty, k) in enumerate(pagine):
        if ty == "T":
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
        if ty == "T":
            corrente = titolo_di.get(i, "")
        if ty == "M" or k == "MAPFIN":
            mappe.append(p)
            voci_mappe.append(("Mappa della lezione" if k == "MAPFIN" else corrente, len(mappe) - 1))
        else:
            dispensa.append(p)
    pos_disp = {id(p): n - 1 for n, p in enumerate(dispensa)}   # posizione nel corpo (la copertina è la 0)
    voci_disp = [(titolo_di[i], pos_disp[id(pagine[i])]) for i, _ in arg]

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
    if etichetta:   # scritta «MAPPE» sulla copertina, sotto la materia
        c.setFillColorRGB(1, 0.9, 0); c.setFont("Helvetica-Bold", 34)
        c.drawString(x0 + 14 * mm, y0 + SH * 0.50, etichetta)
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
