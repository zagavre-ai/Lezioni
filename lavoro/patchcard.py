# Riquadro «Argomenti» (Parte 2, 5:00) con tutte e quattro le voci dentro. Si applica ai piani YUV 4:2:0 1920x1080.
import os, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
F = '/home/user/Lezioni/kit/caratteri/'
X0, Y0, X1, Y1 = 40, 460, 1220, 780
def _render():
    im = Image.new('RGB', (X1-X0, Y1-Y0), (255, 255, 255))
    sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(sh)
    d.rounded_rectangle((80-X0, 490-Y0+10, 1140-X0, 716-Y0+10), 30, fill=(30, 50, 100, 46)); sh = sh.filter(ImageFilter.GaussianBlur(14))
    im.paste(sh, (0, 0), sh); d = ImageDraw.Draw(im)
    d.rounded_rectangle((80-X0, 490-Y0, 1140-X0, 716-Y0), 30, fill=(255, 255, 255), outline=(228, 232, 241), width=2)
    d.rounded_rectangle((115-X0, 516-Y0, 241-X0, 544-Y0), 7, fill=(227, 236, 247))
    fc = ImageFont.truetype(F+'Figtree-ExtraBold.ttf', 15); x = 128-X0
    for ch in 'ARGOMENTI': d.text((x, 522-Y0), ch, font=fc, fill=(32, 96, 175)); x += d.textlength(ch, font=fc)+1.6
    ft = ImageFont.truetype(F+'Figtree-Medium.ttf', int(os.environ.get('PC_FS', '29')))
    def riga(cx, cy, t):
        d.ellipse((cx-3-X0, cy-3-Y0, cx+3-X0, cy+3-Y0), fill=(32, 96, 175)) if t else None
    R = [(128, 580, 149, 'X Agosto'), (128, 626, 149, 'L’assiuolo e Temporale'),
         (641, 580, 664, 'Novembre, Il lampo e Il gelsomino'), (None, 626, 664, 'notturno'),
         (641, 672, 664, 'I Poemetti e le ultime raccolte')]
    for bx, cy, tx, t in R:
        if bx: d.ellipse((bx-3-X0, cy-3-Y0, bx+3-X0, cy+3-Y0), fill=(32, 96, 175))
        d.text((tx-X0, cy-Y0), t, font=ft, fill=(11, 21, 48), anchor='lm')
    return im
_im = _render(); _im.save(os.environ.get('PC_PNG', '/tmp/patchcard.png'))
_p = '/tmp/_pc.png'; _im.save(_p)
_raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', _p, '-pix_fmt', 'yuv420p', '-f', 'rawvideo', '-'], capture_output=True, check=True).stdout
w, h = X1-X0, Y1-Y0
PY = np.frombuffer(_raw[:w*h], np.uint8).reshape(h, w).astype(np.float32)
PU = np.frombuffer(_raw[w*h:w*h+w*h//4], np.uint8).reshape(h//2, w//2).astype(np.float32)
PV = np.frombuffer(_raw[w*h+w*h//4:], np.uint8).reshape(h//2, w//2).astype(np.float32)
# dissolvenza di ingresso misurata sull'originale (scheda Argomenti)
ALPHA = [float(a) for a in os.environ.get('PC_ALPHA', '').split(',') if a] or [1.0]
def applica(fr, k):
    a = ALPHA[k] if k < len(ALPHA) else 1.0
    out = fr.copy(); W, H = 1920, 1080
    Y = out[:W*H].reshape(H, W); U = out[W*H:W*H*5//4].reshape(H//2, W//2); V = out[W*H*5//4:].reshape(H//2, W//2)
    Y[Y0:Y1, X0:X1] = np.clip(235 + a*(PY-235), 0, 255).astype(np.uint8)
    U[Y0//2:Y1//2, X0//2:X1//2] = np.clip(128 + a*(PU-128), 0, 255).astype(np.uint8)
    V[Y0//2:Y1//2, X0//2:X1//2] = np.clip(128 + a*(PV-128), 0, 255).astype(np.uint8)
    return out
