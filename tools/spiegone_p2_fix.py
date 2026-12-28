#!/usr/bin/env python3
# Correzione 28/12: rifà SOLO la grafica a sinistra (titolo/sottotitolo) e la mappa a destra della scena
# "Ripasso della parte precedente" (spiegone Parte 2, fotogrammi 450..3193 del video).
# Fondo animato, intestazione, piè di pagina e voce Kore restano quelli originali: si pulisce il testo sovrapposto
# (inpainting), poi si ridisegna un argomento alla volta, in sincrono con la voce.
# uso: spiegone_p2_fix.py VIDEO.mp4 USCITA.mkv [PREVIEW_DIR] [t1,t2,...]
import sys, os, subprocess, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

KIT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'kit', 'caratteri')
DISP = os.environ.get('DISPENSA', '/home/user/work/psico/consegna/psicologia-I-II-lez02/dispensa.pdf')
F0, F1 = 450, 3194            # frame sostituiti [F0,F1)
W, H = 1920, 1080
FPS = 30
# (tempo relativo alla scena in s, titolo, sottotitolo, pagina dispensa della mappa)
STEPS = [
    (0.0,  "Che cos'è la mente", "Psiche e logos · processi mentali", 7),
    (25.0, "Le origini filosofiche", "Platone e Aristotele · Cartesio · dualismo", 7),
    (35.9, "Il cervello e Phineas Gage", "Cervello, emozioni e personalità", 27),
    (46.9, "La psicologia scientifica", "Fechner · Donders · Wilhelm Wundt a Lipsia", 34),
    (62.0, "Le prime scuole di pensiero", "Strutturalismo · Funzionalismo · Gestalt", 49),
]
TX, MAXW = 102, 640
SUBW = 620
T_BASE, T_LH, S_GAP, S_LH = 175, 80, 64, 52
BAR = (255, 255, 255)
SUB = (210, 227, 255)

def wrap(draw, txt, font, maxw):
    righe, cur = [], ''
    for w in txt.split(' '):
        t = (cur + ' ' + w).strip()
        if draw.textlength(t, font=font) <= maxw: cur = t
        else: righe.append(cur); cur = w
    righe.append(cur); return righe

def layer_testo(titolo, sub):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    ft = ImageFont.truetype(f'{KIT}/BricolageGrotesque-ExtraBold.ttf', 70)
    fs = ImageFont.truetype(f'{KIT}/Figtree-Medium.ttf', 40)
    y = T_BASE
    for r in wrap(d, titolo, ft, MAXW):
        d.text((TX, y), r, font=ft, fill=BAR + (255,), anchor='ls'); y += T_LH
    y = y - T_LH + S_GAP
    for r in wrap(d, sub, fs, SUBW):
        d.text((TX, y), r, font=fs, fill=SUB + (255,), anchor='ls'); y += S_LH
    return np.asarray(im).astype(np.float32)

def carta(pagina):
    out = f'/tmp/carta_{pagina}'
    subprocess.run(['pdftoppm', '-r', '220', '-f', str(pagina), '-l', str(pagina), '-png', DISP, out], check=True)
    fn = [f for f in os.listdir('/tmp') if f.startswith(f'carta_{pagina}-')][0]
    im = Image.open('/tmp/' + fn).convert('RGB'); w, h = im.size
    sh = round(w * 9 / 16); top = (h - sh) // 2
    im = im.crop((0, top, w, top + sh)).resize((1060, 600), Image.LANCZOS)
    m = Image.new('L', (1060, 600), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, 1059, 599), radius=14, fill=255)
    rgba = im.convert('RGBA'); rgba.putalpha(m)
    return np.asarray(rgba).astype(np.float32)

def ombra():
    m = Image.new('L', (W, H), 0)
    ImageDraw.Draw(m).rounded_rectangle((760, 230 + 10, 1819, 829 + 10), radius=14, fill=255)
    m = m.filter(ImageFilter.GaussianBlur(14))
    return (np.asarray(m).astype(np.float32) / 255 * 0.45)[:, :, None]

def pulisci(fr):
    out = np.ascontiguousarray(fr.copy())
    # 1) testo sovrapposto (titolo/sottotitolo): maschera sui pixel chiari, fuori dalla carta
    y0, y1, x1 = 112, 520, 1900
    z = np.ascontiguousarray(out[y0:y1, :x1])
    m = (z[:, :, 0] > 55).astype(np.uint8) * 255
    m[(222 - y0):, 750:] = 0
    m = cv2.dilate(m, np.ones((9, 9), np.uint8))
    out[y0:y1, :x1] = cv2.inpaint(z, m, 6, cv2.INPAINT_TELEA)
    # 2) buco della carta e della sua ombra: inpainting a bassa risoluzione (fondo liscio)
    small = cv2.resize(out, (W // 4, H // 4), interpolation=cv2.INTER_AREA)
    mk = np.zeros(small.shape[:2], np.uint8); mk[215 // 4:895 // 4, 690 // 4:1880 // 4] = 255
    small = cv2.inpaint(small, mk, 4, cv2.INPAINT_TELEA)
    big = cv2.resize(small, (W, H), interpolation=cv2.INTER_LINEAR)
    out[215:895, 690:1880] = big[215:895, 690:1880]
    return out

def main():
    src, dst = sys.argv[1], sys.argv[2]
    prev = sys.argv[3] if len(sys.argv) > 3 else None
    ptimes = [float(x) for x in sys.argv[4].split(',')] if len(sys.argv) > 4 else []
    L = [layer_testo(t, s) for _, t, s, _ in STEPS]
    pag = sorted(set(p for *_, p in STEPS)); C = {p: carta(p) for p in pag}
    SH = ombra()
    n = F1 - F0
    ref_foot = None
    if prev:
        os.makedirs(prev, exist_ok=True)
        frames_wanted = {F0 + int(t * FPS) for t in ptimes}
    dec = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', str(F0 / FPS), '-i', src, '-frames:v', str(n),
        '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
    enc = None
    if not prev:
        enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS),
            '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-pix_fmt', 'yuv420p', '-r', '30', dst], stdin=subprocess.PIPE)
    foots = []
    for i in range(n):
        buf = dec.stdout.read(W * H * 3)
        if len(buf) < W * H * 3: print('fine anticipata', i); break
        fr8 = np.frombuffer(buf, np.uint8).reshape(H, W, 3); fr = fr8.astype(np.float32)
        if prev and (F0 + i) > max(frames_wanted): break
        if prev and (F0 + i) not in frames_wanted: continue
        # fattore di dissolvenza della scena (dal piè di pagina)
        fm = fr[1031:1053, 82:381, 0].max()
        if ref_foot is None:
            # riferimento: piè di pagina a scena piena (frame ~ 60)
            ref_foot = max(fm, 1.0) if i >= 60 else None
        a_scena = 1.0 if i >= 60 else min(1.0, fm / 176.0)   # prima del 60 stimato dal piè; dopo: pieno, salvo coda
        if i >= n - 45: a_scena = min(1.0, fm / 176.0)
        t = i / FPS
        out = pulisci(fr8).astype(np.float32)
        # carta
        k = max(j for j, s in enumerate(STEPS) if s[0] <= t)
        cur = C[STEPS[k][3]]; cw = 1.0
        if k > 0 and STEPS[k][3] != STEPS[k - 1][3] and t - STEPS[k][0] < 0.5:
            cw = (t - STEPS[k][0]) / 0.5; old = C[STEPS[k - 1][3]]
            cur = old * (1 - cw) + cur * cw
        out[:, :] = out * (1 - SH * a_scena)
        reg = out[230:830, 760:1820]
        al = cur[:, :, 3:4] / 255 * a_scena
        out[230:830, 760:1820] = reg * (1 - al) + cur[:, :, :3] * al
        # testo
        T = STEPS[k][0]
        if t - T < 0.05: ta = 0.0 if k > 0 else 1.0
        elif t - T < 0.45: ta = (t - T - 0.05) / 0.4
        else: ta = 1.0
        if k + 1 < len(STEPS):
            Tn = STEPS[k + 1][0]
            if Tn - t < 0.2: ta = min(ta, max(0.0, (Tn - t) / 0.2))
        if ta > 0:
            lay = L[k]; aa = lay[:, :, 3:4] / 255 * ta * a_scena
            out = out * (1 - aa) + lay[:, :, :3] * aa
        res = np.clip(out + 0.5, 0, 255).astype(np.uint8)
        if prev:
            cv2.imwrite(f'{prev}/p_{i / FPS:06.2f}.png', res[:, :, ::-1])
        else:
            enc.stdin.write(res.tobytes())
        if i % 300 == 0: print(i, flush=True)
    if prev: dec.kill()
    if enc: enc.stdin.close(); enc.wait()
    dec.stdout.close()

if __name__ == '__main__':
    main()
