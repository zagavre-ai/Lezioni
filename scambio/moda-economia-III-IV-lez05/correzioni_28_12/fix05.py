#!/usr/bin/env python3
# Correzione 28/12 Economia 5: acquerelli con le proporzioni giuste (contain, margine bianco).
# uso: fix05.py NOME   (COP, A1..A8)  -> f05/seg_NOME.mp4 + f05/seg_NOME.json
import sys, json, subprocess, numpy as np
from PIL import Image
W, H, FPS = 1920, 1080, 30
IMG = '/home/user/work/voci05/scambio/moda-economia-III-IV-lez05/img/'
SRC = '/home/user/work/v05.mp4'
SC = {
 'COP': (15.018, 23.68, (1040, 110, 800, 860), 'IMG_COPERTINA.png'),
 'A1': (210.798, 55.67, (40, 130, 920, 900), 'IMG_A1_livelli.png'),
 'A2': (484.819, 48.133, (40, 130, 920, 900), 'IMG_A2_assortimento.png'),
 'A3': (857.021, 51.34, (40, 130, 920, 900), 'IMG_A3_stili.png'),
 'A4': (1342.537, 57.433, (40, 130, 920, 900), 'IMG_A4_collezione.png'),
 'A5': (1667.327, 54.133, (40, 130, 920, 900), 'IMG_A5_ciclo.png'),
 'A6': (2238.569, 63.0, (40, 130, 920, 900), 'IMG_A6_marchio.png'),
 'A7': (2585.115, 53.4, (40, 130, 920, 900), 'IMG_A7_equity.png'),
 'A8': (2845.708, 54.933, (40, 130, 920, 900), 'IMG_A8_cobranding.png'),
}
INSET = 24
name = sys.argv[1]
s, d, card, imgf = SC[name]
e = s + d
cx, cy, cw, ch = card
rx, ry, rw, rh = cx + INSET, cy + INSET, cw - 2 * INSET, ch - 2 * INSET
keys = [float(x) for x in open('/home/user/work/f05/keys.txt')]
ks = max(k for k in keys if k <= s - 0.6)
ke = min(k for k in keys if k >= e + 0.6)
n0, n1 = round(ks * FPS), round(ke * FPS)
N = n1 - n0
print(name, 'segmento', ks, ke, 'frame', N, flush=True)

def decode(crop=None, vf_extra=''):
    vf = f'crop={crop[2]}:{crop[3]}:{crop[0]}:{crop[1]}' if crop else 'null'
    cmd = ['ffmpeg', '-v', 'error', '-ss', f'{ks:.6f}', '-i', SRC, '-frames:v', str(N), '-vf', vf, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-']
    p = subprocess.Popen(cmd, stdout=subprocess.PIPE, bufsize=10**8)
    w, h = (crop[2], crop[3]) if crop else (W, H)
    return p, w, h

# ---- passo 1: analisi della regione
p, w, h = decode((cx, cy, cw, ch))
D = []; BB = []; PIX = []; REGS = []
i = 0
while True:
    b = p.stdout.read(w * h * 3)
    if len(b) < w * h * 3: break
    afull = np.frombuffer(b, np.uint8).reshape(h, w, 3)
    a = afull[INSET:-INSET, INSET:-INSET]
    g = a.min(axis=2)
    D.append(float((255 - g.astype(np.float32)).mean()))
    m = g < 230
    ys, xs = np.where(m)
    if len(xs) > 200: BB.append((xs.min(), xs.max(), ys.min(), ys.max()))
    else: BB.append(None)
    PIX.append(a[6:12, 6:12].reshape(-1, 3).mean(axis=0))
    if name == 'COP': REGS.append(afull.copy())
    i += 1
assert i == N, (i, N)
D = np.array(D); PIX = np.array(PIX)
t_of = lambda i: (n0 + i) / FPS
# regione di passaggio: tra s-0.4 e e+0.4
i_s = int(round((s - 0.4) * FPS) - n0); i_e = int(round((e + 0.4) * FPS) - n0)
mid = slice(int(round((s + 15) * FPS) - n0), int(round((e - 3) * FPS) - n0))
Dss = float(np.median(D[mid]))
cover = name == 'COP'
if not cover:
    # fade in: frame bianco = minimo di D vicino a s
    f_w = i_s + int(np.argmin(D[i_s:i_s + int(0.8 * FPS)]))
    # fade out: primo frame dopo il tratto fermo con D < 0.05*Dss
    j0 = int(round((e - 3) * FPS) - n0)
    f_e = next(j for j in range(j0, N) if D[j] < 0.05 * Dss)
    fi0, fi1 = f_w, f_w + 9            # a=0 .. a=1
    fo0, fo1 = f_e - 9, f_e            # a=1 .. a=0
else:
    v = PIX.mean(axis=1)
    Bin = v[int(round((s - 0.2) * FPS) - n0)]
    # fade-in: a=0 quando v inizia a salire
    base = v[int(round((s - 0.1) * FPS) - n0)]
    f_w = next(j for j in range(i_s, N) if v[j+1]-v[j] > 3 and v[j+2]-v[j+1] > 3 and v[j+3]-v[j+2] > 3 and v[j]-v[j-1] <= 3)
    # ultimo frame con v non ancora 255
    full = next(j for j in range(f_w + 1, N) if v[j+1] <= v[j] + 1)
    fi0, fi1 = f_w, full
    j0 = int(round((e - 3) * FPS) - n0)
    f_o1 = next(j for j in range(j0, N) if v[j] < v[j-1] - 5)
    fo0, fo1 = f_o1 - 1, None
    # fine fade-out: v smette di salire
    j = f_o1
    while v[j + 1] < v[j] - 1: j += 1
    fo1 = j  # a=0
    f_e = fo1
print('fade-in', fi0, fi1, 'fade-out', fo0, fo1, 'Dss', round(Dss, 2), flush=True)

def alpha(i):
    if i < fi0 or i >= (fo1 if cover else f_e): return 0.0
    if i < fi1: return (i - fi0) / (fi1 - fi0)
    if i <= fo0: return 1.0
    if cover: return 1.0 - (i - fo0) / (fo1 - fo0)
    return (f_e - i) / (f_e - fo0)
# controllo a con la misura
if not cover:
    dev = max(abs(alpha(i) - min(1, D[i] / Dss)) for i in range(fi1, fi1 + 1)) if False else None
# ---- zoom z(t) misurato sulle larghezze del contenuto (a=1)
meas = {}
ok = [i for i in range(fi1, fo0 + 1) if BB[i] is not None]
wf = np.median([BB[i][1] - BB[i][0] for i in ok[-int(10 * FPS):]])
hf = np.median([BB[i][3] - BB[i][2] for i in ok[-int(10 * FPS):]])
for i in ok:
    meas[i] = ((BB[i][1] - BB[i][0]) / wf + (BB[i][3] - BB[i][2]) / hf) / 2
ii = np.array(sorted(meas)); zz = np.array([meas[i] for i in ii])
# fine rampa: primo frame con z>=0.999 in modo stabile
ramp_end = next(i for i in ii if all(meas.get(j, 1) >= 0.9985 for j in range(i, i + 30)))
sel = ii[(ii <= ramp_end)]
# anticipo il polinomio fino all'inizio della dissolvenza
pol = np.polyfit(sel - fi0, np.array([meas[i] for i in sel]), 3)
def zf(i):
    if i >= ramp_end: return 1.0
    return float(min(1.0, np.polyval(pol, i - fi0)))
print('z0', round(zf(fi0), 3), 'ramp_end', ramp_end - fi0, 'frame dopo l\'inizio', flush=True)

# ---- immagine originale
src = Image.open(IMG + imgf).convert('RGB')
sw, sh = src.size
cache = {}
mk = Image.new('L', (cw * 4, ch * 4), 0)
from PIL import ImageDraw
ImageDraw.Draw(mk).rounded_rectangle([8, 8, cw * 4 - 9, ch * 4 - 9], radius=80, fill=255)
MASK = (np.asarray(mk.resize((cw, ch), Image.LANCZOS)).astype(np.float32) / 255.0)[:, :, None]
def canvas(z):
    w_ = max(2, round(rw * z)); h_ = round(w_ * sh / sw)
    if w_ in cache: return cache[w_]
    im = src.resize((w_, h_), Image.LANCZOS)
    c = Image.new('RGB', (cw, ch), (255, 255, 255))
    c.paste(im, ((cw - w_) // 2, (ch - h_) // 2))
    arr = np.asarray(c).astype(np.float32)
    if len(cache) > 400: cache.clear()
    cache[w_] = arr
    return arr
frame_size_report = (round(rw), round(rw * sh / sw))

# ---- passo 2: decodifica completa, sostituzione, codifica
pd_, _, _ = decode(None)
out = f'/home/user/work/f05/seg_{name}.mp4'
enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', '30', '-i', '-',
    '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-maxrate', '16M', '-bufsize', '32M', '-pix_fmt', 'yuv420p', '-r', '30', '-an', out], stdin=subprocess.PIPE)
Bfade_in = None; Bfade_out = None
touched = 0
for i in range(N):
    b = pd_.stdout.read(W * H * 3)
    assert len(b) == W * H * 3, i
    fr = np.frombuffer(b, np.uint8).reshape(H, W, 3)
    a_ = alpha(i)
    last = (fo1 if cover else f_e)
    if a_ > 0 or (cover and i == last) :
        if cover:
            Bfade_in = REGS[fi0].astype(np.float32); Bfade_out = REGS[fo1].astype(np.float32)
        reg_old = fr[cy:cy + ch, cx:cx + cw].astype(np.float32)
        if a_ > 0:
            c = canvas(zf(i))
            if a_ >= 1: new = c
            else:
                if cover:
                    if i < fi1: B = Bfade_in
                    else: B = Bfade_out
                else: B = 255.0
                new = (1 - a_) * B + a_ * c
            fr = fr.copy()
            fr[cy:cy + ch, cx:cx + cw] = np.clip(reg_old * (1 - MASK) + new * MASK + 0.5, 0, 255).astype(np.uint8)
            touched += 1
    if cover and i == fo1:
        pass
    enc.stdin.write(fr.tobytes())
    if cover and Bfade_out is None and i == fo1 - 0:
        pass
enc.stdin.close(); enc.wait(); pd_.wait()
json.dump({'name': name, 'ks': ks, 'ke': ke, 'frames': N, 'touched': touched, 'fi0': fi0, 'fi1': fi1, 'fo0': fo0, 'fo1': fo1 if cover else f_e,
           'img_in_video': frame_size_report}, open(f'/home/user/work/f05/seg_{name}.json', 'w'))
print('fatto', name, 'toccati', touched, flush=True)
