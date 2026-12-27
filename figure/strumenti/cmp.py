#!/usr/bin/env python3
"""confronto 4x: originale (Lanczos) contro SVG rasterizzato. Scarto contorni (come il controllo della revisione) + affiancato."""
import sys, numpy as np, cv2, subprocess, os, json
from PIL import Image
from scipy import ndimage as ndi
src, svg, outprefix = sys.argv[1:4]
png = outprefix + '_svg4x.png'
subprocess.run(['node', os.path.join(os.path.dirname(__file__), 'render.js'), svg, png, '4'], check=True, cwd=os.path.dirname(__file__))
o = np.array(Image.open(src).convert('RGB'))
h, w = o.shape[:2]
bx = os.path.join('/tmp/claude-0/s/751120197615/scratchpad/boxes', os.path.basename(svg).replace('.svg', '_boxes.json'))
if os.path.exists(bx):
    for x0, y0, x1, y1 in json.load(open(bx)): o[max(y0-2,0):y1+2, max(x0-2,0):x1+2] = 255
O = cv2.resize(o, (w * 4, h * 4), interpolation=cv2.INTER_LANCZOS4)
S = np.array(Image.open(png).convert('RGB'))
S = S[:h * 4, :w * 4]
if os.path.exists(bx):
    for x0, y0, x1, y1 in json.load(open(bx)): S[max(y0-2,0)*4:(y1+2)*4, max(x0-2,0)*4:(x1+2)*4] = 255
def mask(a):
    m = (a.min(-1) < 215).astype(np.uint8)
    return cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)).astype(bool)
def edge(m):
    return m & ~ndi.binary_erosion(m)
mo, ms = mask(O), mask(S)
eo, es = edge(mo), edge(ms)
d_o2s = ndi.distance_transform_edt(~es)[eo] / 4
d_s2o = ndi.distance_transform_edt(~eo)[es] / 4
def st(d):
    return dict(media=round(float(d.mean()), 2), p95=round(float(np.percentile(d, 95)), 2), p99=round(float(np.percentile(d, 99)), 2), max=round(float(d.max()), 2),
                oltre15=round(float((d > 1.5).mean() * 100), 2), oltre2=round(float((d > 2).mean() * 100), 2))
r = {'orig_to_svg': st(d_o2s), 'svg_to_orig': st(d_s2o)}
# colori: pixel per classe approssimata
def cnt(a):
    r_, g_, b_ = a[..., 0].astype(int), a[..., 1].astype(int), a[..., 2].astype(int)
    return dict(rosso=int(((r_ > 180) & (g_ < 130) & (b_ < 140)).sum() // 16), verde=int(((g_ > r_ + 25) & (g_ > b_ + 15)).sum() // 16),
                scuri=int((a.max(-1) < 130).sum() // 16), inchiostro=round(float((255 - a.mean(-1)).sum() / 255 / 16), 1))
r['colori_orig'] = cnt(O); r['colori_svg'] = cnt(S)
# mappa differenze
diff = np.abs(O.astype(int) - S.astype(int)).max(-1)
r['pixel_diff>80_%'] = round(float((diff > 80).mean() * 100), 3)
json.dump(r, open(outprefix + '_cmp.json', 'w'), indent=1)
print(json.dumps(r))
# affiancato (meta' risoluzione) e overlay
half = lambda a: cv2.resize(a, (a.shape[1] // 2, a.shape[0] // 2), interpolation=cv2.INTER_AREA)
ov = O.copy(); ov[eo] = (255, 0, 0); ov[es & ~eo] = (0, 120, 255)
Image.fromarray(np.concatenate([half(O), half(S)], 1)).save(outprefix + '_side.png')
Image.fromarray(half(ov)).save(outprefix + '_overlay.png')
