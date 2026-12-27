"""uso: confronta.py originale.png render4x.png [ymax_orig]  -> scarti dei contorni (px dell'originale)"""
import sys, numpy as np, cv2
from PIL import Image
o = np.array(Image.open(sys.argv[1]).convert('RGB')).astype(np.float32)
r = np.array(Image.open(sys.argv[2]).convert('RGB')).astype(np.float32)
H, W = o.shape[:2]; S = r.shape[1] // W
ou = cv2.resize(o, None, fx=S, fy=S, interpolation=cv2.INTER_LANCZOS4)
def mask(a):  # inchiostro a meta' del picco (stessa definizione su originale e rifatto)
    d = 255 - a.min(2)
    pk = np.percentile(d[d > 20], 97)
    m = (d > 0.3 * pk).astype(np.uint8)
    return cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
mo, mr = mask(ou), mask(r[:ou.shape[0], :ou.shape[1]])
# escludi le zone di scritte: argomenti x0,y0,x1,y1 (px originale) dopo i primi due
for i in range(3, len(sys.argv), 4):
    x0, y0, x1, y1 = [int(v) * S for v in sys.argv[i:i+4]]
    mo[y0:y1, x0:x1] = 0; mr[y0:y1, x0:x1] = 0
def edge(m): return m - cv2.erode(m, np.ones((3, 3), np.uint8))
eo, er = edge(mo), edge(mr)
dt_r = cv2.distanceTransform(1 - er, cv2.DIST_L2, 5) / S
dt_o = cv2.distanceTransform(1 - eo, cv2.DIST_L2, 5) / S
def stats(d, e, nome):
    v = d[e > 0]
    print(f'{nome}: medio {v.mean():.2f} p95 {np.percentile(v,95):.2f} p99 {np.percentile(v,99):.2f} max {v.max():.2f}  >1.5px {100*(v>1.5).mean():.2f}%  >2px {100*(v>2).mean():.2f}%')
stats(dt_r, eo, 'orig->rifatto')
stats(dt_o, er, 'rifatto->orig')
# mappa dei difetti
bad = ((dt_r > 1.5) & (eo > 0)) | ((dt_o > 1.5) & (er > 0))
out = np.stack([np.maximum(mo, mr)*0+255]*3, 2).astype(np.uint8)
out[mo > 0] = (160, 160, 160)
out[mr > 0] = np.where(mo[mr > 0, None] > 0, out[mr > 0], (0, 0, 255))
bd = cv2.dilate(bad.astype(np.uint8), np.ones((9, 9), np.uint8))
out[bd > 0] = (255, 0, 0)
Image.fromarray(out).save(sys.argv[2].replace('.png', '_diff.png'))
print('pixel difettosi (px4):', int(bad.sum()))
