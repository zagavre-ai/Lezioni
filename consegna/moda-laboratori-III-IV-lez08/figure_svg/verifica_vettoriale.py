#!/usr/bin/env python3
"""Confronto a 4x tra il disegno vettoriale (SVG) e l'immagine originale della docente.
uso: python3 verifica_vettoriale.py check/manifest.json
Per ogni componente: render a 4x dell'SVG (già fatto da render4.js: check/<nome>_mio4x.png), ritaglio dell'originale
ingrandito 4x (Lanczos), mascheratura delle scritte (le scritte si confrontano a parole, non a pixel), bordi (Canny) di entrambi,
distanza di ogni bordo dall'altro (trasformata di distanza). Si riportano: mediana, 95°, 99° percentile, massimo, e la quota di bordi
entro 1,5 px (rette) e 2 px (curve) misurati a 4x. Scrive check/esito.json e check/diff_<nome>.png (rosso = bordo mio senza riscontro, blu = bordo originale mancante)."""
import json,sys,os,numpy as np,cv2
from PIL import Image
man=json.load(open(sys.argv[1])); base=os.path.dirname(sys.argv[1]); res=[]
for m in man:
    n=m['nome']; x,y,w,h=m['regione_originale']
    mine=np.array(Image.open(f"{base}/{n}_mio4x.png").convert('RGB'))
    sc=m.get('escala_originale',1.0)  # unità SVG -> pixel originali
    O=Image.open(m['originale']).convert('RGB'); x0,y0=int(round(x*sc)),int(round(y*sc)); W,H=int(round(w*sc)),int(round(h*sc))
    crop=O.crop((x0,y0,x0+W,y0+H)); orig=np.array(crop.resize((int(round(w*4)),int(round(h*4))),Image.LANCZOS))
    hh=min(mine.shape[0],orig.shape[0]); ww=min(mine.shape[1],orig.shape[1]); mine=mine[:hh,:ww]; orig=orig[:hh,:ww]
    mask=np.ones((hh,ww),np.uint8)
    for t in json.load(open(f"{base}/{n}_testi.json")):
        a=int(max(0,4*t['x']-14)); b=int(max(0,4*t['y']-14)); c=int(min(ww,4*(t['x']+t['w'])+14)); d=int(min(hh,4*(t['y']+t['h'])+14)); mask[b:d,a:c]=0
    def edges(im):
        g=cv2.GaussianBlur(cv2.cvtColor(im,cv2.COLOR_RGB2GRAY),(0,0),1.6)
        e=cv2.Canny(g,18,48); return e
    em=edges(mine); eo=edges(orig); em[mask==0]=0; eo[mask==0]=0
    def lunghi(e,minpx=90):
        n_,lab,st,_=cv2.connectedComponentsWithStats(e,connectivity=8); keep=np.zeros_like(e)
        for i in range(1,n_):
            if st[i,cv2.CC_STAT_AREA]>=minpx: keep[lab==i]=255
        return keep
    em=lunghi(em); eo=lunghi(eo)   # si tengono solo i bordi lunghi (rette e curve): le scritte hanno bordi corti
    # le scritte dell'originale restano fuori dal confronto: si toglie anche il loro bordo con una maschera sul risultato dell'originale
    dm=cv2.distanceTransform((em==0).astype(np.uint8),cv2.DIST_L2,3); do=cv2.distanceTransform((eo==0).astype(np.uint8),cv2.DIST_L2,3)
    a=do[em>0]; b=dm[eo>0]   # a: dei miei bordi, distanza dal più vicino dell'originale; b: viceversa
    pct=lambda v,q: float(np.percentile(v,q)) if len(v) else 0.0
    r={'nome':n,'bordi_miei':int((em>0).sum()),'bordi_orig':int((eo>0).sum()),
       'mio->orig_px4x':{'p50':round(pct(a,50),2),'p95':round(pct(a,95),2),'p99':round(pct(a,99),2),'max':round(float(a.max()) if len(a) else 0,2),'entro_1.5px':round(float((a<=1.5).mean()),4) if len(a) else None,'entro_2px':round(float((a<=2).mean()),4) if len(a) else None},
       'orig->mio_px4x':{'p50':round(pct(b,50),2),'p95':round(pct(b,95),2),'p99':round(pct(b,99),2),'max':round(float(b.max()) if len(b) else 0,2),'entro_1.5px':round(float((b<=1.5).mean()),4) if len(b) else None,'entro_2px':round(float((b<=2).mean()),4) if len(b) else None}}
    res.append(r)
    vis=np.full((hh,ww,3),255,np.uint8); vis[eo>0]=(0,0,255); vis[em>0]=(255,0,0); vis[(em>0)&(eo>0)]=(0,0,0)
    big_m=np.zeros((hh,ww),np.uint8); big_m[(em>0)&(a.size>0)]=0
    # evidenzia i bordi miei lontani >2px (rosso) e quelli originali lontani >2px (blu)
    far_m=(em>0)&(do>2); far_o=(eo>0)&(dm>2)
    vis=np.full((hh,ww,3),255,np.uint8); vis[(em>0)&~far_m]=(150,150,150); vis[(eo>0)&~far_o]=(150,150,150); vis[far_m]=(255,0,0); vis[far_o]=(0,90,255)
    Image.fromarray(vis).save(f"{base}/diff_{n}.png")
    print(n,'mio->orig p95',r['mio->orig_px4x']['p95'],'<=2px',r['mio->orig_px4x']['entro_2px'],'| orig->mio p95',r['orig->mio_px4x']['p95'],'<=2px',r['orig->mio_px4x']['entro_2px'])
json.dump(res,open(f"{base}/esito.json",'w'),indent=1)
