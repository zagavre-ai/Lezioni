import sys; sys.path.insert(0,'/home/user/Lezioni/figure/strumenti')
from build import *
im = load('/tmp/claude-0/s/959506273160/scratchpad/l12/o16.png'); H,W,_=im.shape
sel = np.zeros((H,W),bool); sel[:615]=True
w = weight_for(im,(70,70,70)); w=np.where(sel,w,0)
pk=np.percentile(w[w>0.05],97)
w4=up(w.astype(np.float32))
polys,m4 = line_paths3(w4, 0.5*pk)
L,wd,a = calib_stroke(w,polys,m4)
col=255-a*(255-70)
sm=stroke_mask(polys,m4.shape,wd)
patch,resn=residual_patches(m4,sm)
print(L,wd,a,'res',resn)
texts = [('Mappa intera del davanti',(26,658,183,671)),('del cappotto a doppio petto',(27,674,198,687))]
c=rgbhex((col,col,col))
svg=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}"><rect width="{W}" height="{H}" fill="#fff"/>',
     f'<g fill="none" stroke="{c}" stroke-width="{wd:.2f}" stroke-linecap="round" stroke-linejoin="round">']
svg += [f'<path d="{to_d(p)}"/>' for p in polys]
svg.append(f'</g><path fill="{c}" d="{patch}"/><g font-family="Figtree, sans-serif">')
for s,b in texts: svg.append(text_el(s,b,text_color(im,b)))
svg.append('</g></svg>')
open(WORK+'fig16.svg','w').write('\n'.join(svg))
