import sys, cv2, numpy as np, cairosvg, io
sys.path.insert(0,'.')
from tr import masks
import subprocess, os
def render(svg, W, H, scale=1):
    env=dict(os.environ, NODE_PATH=subprocess.check_output(['npm','root','-g']).decode().strip())
    subprocess.check_call(['node','/tmp/claude-0/s/789085504620/scratchpad/tools/render.js',svg,'/tmp/_r.png',str(scale)],env=env)
    return cv2.imread('/tmp/_r.png')
def compare(png, svg, out, ex=''):
    im = cv2.imread(png); H, W = im.shape[:2]
    r = render(svg, W, H)
    def ink(x):
        b,g,rr=[x[...,i].astype(int) for i in range(3)]
        return ((np.max(x,2).astype(int)-np.min(x,2).astype(int))>45)|(x.mean(2)<175)
    a, b = ink(im), ink(r)
    da = cv2.distanceTransform((~b).astype(np.uint8), cv2.DIST_L2, 3)  # distanza da inchiostro svg
    db = cv2.distanceTransform((~a).astype(np.uint8), cv2.DIST_L2, 3)
    miss = a & (da > 1.5); extra = b & (db > 1.5)
    for bx in [e for e in ex.split(';') if e]:
        x0,y0,x1,y1=map(int,bx.split(',')); miss[y0:y1,x0:x1]=False; extra[y0:y1,x0:x1]=False; a[y0:y1,x0:x1]=False; b[y0:y1,x0:x1]=False
    print(f"ink orig {a.sum()} svg {b.sum()} | orig non coperto >1.5px: {miss.sum()} ({100*miss.sum()/max(a.sum(),1):.1f}%) | svg in piu >1.5px: {extra.sum()} ({100*extra.sum()/max(b.sum(),1):.1f}%)")
    vis = np.full((H, W, 3), 255, np.uint8)
    vis[a & b] = (150,150,150); vis[miss] = (0,0,255); vis[extra] = (255,120,0)
    vis = cv2.resize(vis, None, fx=2, fy=2, interpolation=cv2.INTER_NEAREST)
    cv2.imwrite(out, vis)
if __name__ == '__main__':
    compare(*sys.argv[1:5])
