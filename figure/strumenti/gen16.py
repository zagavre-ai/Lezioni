import sys; sys.path.insert(0,'.')
from lib import *
src='/tmp/claude-0/s/959506273160/scratchpad/l12/o16.png'
im = load(src); H,W,_=im.shape
c = classes(im)
lum = im.mean(2)
txt = np.zeros((H,W),bool); txt[615:,:]=True
wt = np.clip((255-lum)/255.0,0,1); wt[txt]=0
wt4 = up(wt.astype(np.float32))
peak = np.percentile(wt[wt>0.08],95)
ds,polys,tot = line_paths2(wt4, thr=0.5*peak*0.55, sigma=2.0, eps=2.0, minlen=10)
L = tot/S
ink = wt.sum()
col=70
w = ink/(L*((255-col)/255))
print('L',L,'ink',ink,'w',w)
svg=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">',
 f'<rect width="{W}" height="{H}" fill="#fff"/>',
 f'<g fill="none" stroke="rgb({col},{col},{col})" stroke-width="{w:.2f}" stroke-linejoin="round">']
svg+= [f'<path d="{d}"/>' for d in ds]
svg.append('</g>')
svg.append('<g font-family="Figtree" fill="#606060">')
for s,box in [('Mappa intera del davanti',(26,658,183,671)),('del cappotto a doppio petto',(27,674,198,687))]:
    size,x,y = fit_text(s,box)
    svg.append(f'<text x="{x:.2f}" y="{y:.2f}" font-size="{size:.2f}">{s}</text>')
svg.append('</g></svg>')
open('/tmp/claude-0/s/959506273160/scratchpad/l12/fig16.svg','w').write('\n'.join(svg))
