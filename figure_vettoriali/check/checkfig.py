#!/usr/bin/env python3
"""Controllo al millesimo: confronta SVG ridisegnato e originale della prof a 4x.
uso: python3 checkfig.py sNN [sMM ...]   (cerca figs/sNN.png e figs/sNN.svg)
Produce: check/out/sNN_diff.png (rosso = solo originale, blu = solo SVG), sNN_text.json, e stampa le misure.
Misure in pixel a 1080p (figura mostrata nel riquadro 1440x830)."""
import sys,os,json,cv2,numpy as np
from playwright.sync_api import sync_playwright
FIG=os.environ.get('FIGS','/home/user/w/figs'); OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'out'); os.makedirs(OUT,exist_ok=True)
S=4
def render(svg,w,h):
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--no-sandbox'])
        pg=b.new_page(viewport={'width':w,'height':h},device_scale_factor=S)
        pg.goto('file://'+os.path.abspath(svg)); pg.wait_for_timeout(500)
        pg.screenshot(path=f'{OUT}/_r.png')
        texts=pg.evaluate("""()=>[...document.querySelectorAll('text')].map(t=>{const r=t.getBoundingClientRect();return {t:t.textContent,x:r.x,y:r.y,w:r.width,h:r.height,font:getComputedStyle(t).fontFamily}})""")
        imgs=pg.evaluate("""()=>[...document.querySelectorAll('image')].map(t=>{const r=t.getBoundingClientRect();return {x:r.x,y:r.y,w:r.width,h:r.height}})""")
        b.close()
    return cv2.imread(f'{OUT}/_r.png'),texts,imgs
INK=int(os.environ.get('INK','215'))
CLOSE=int(os.environ.get('CLOSE','0'))   # >0: campiture a tratteggio fitto (s32) trattate come forme piene
def lines(img,thr=150):
    g=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY); hsv=cv2.cvtColor(img,cv2.COLOR_BGR2HSV)
    ink=((g<INK)|(hsv[:,:,1]>45)).astype(np.uint8)
    ink=cv2.morphologyEx(ink,cv2.MORPH_CLOSE,np.ones((CLOSE or 3,CLOSE or 3),np.uint8))
    return (ink-cv2.erode(ink,np.ones((3,3),np.uint8))).astype(np.uint8)  # bordo dell'inchiostro (linee e campiture)
def run(n):
    src=cv2.imread(f'{FIG}/{n}.png'); h,w=src.shape[:2]
    up=cv2.resize(src,None,fx=S,fy=S,interpolation=cv2.INTER_CUBIC)
    r,texts,imgs=render(f'{FIG}/{n}.svg',w,h)
    r=cv2.resize(r,(up.shape[1],up.shape[0]))
    mask_t=np.zeros(up.shape[:2],np.uint8)
    for t in texts:
        x0,y0=int((t['x']-2)*S),int((t['y']-2)*S); x1,y1=int((t['x']+t['w']+2)*S),int((t['y']+t['h']+2)*S)
        mask_t[max(0,y0):y1,max(0,x0):x1]=1
    for t in imgs:  # fotografie dei tessuti: raster dentro l'SVG, non si confrontano le linee
        x0,y0=int(t['x']*S),int(t['y']*S); mask_t[max(0,y0-4):int((t['y']+t['h'])*S)+4,max(0,x0-4):int((t['x']+t['w'])*S)+4]=1
    A=lines(up)&(1-mask_t); B=lines(r)&(1-mask_t)
    # le righe fini dell'originale a bassa risoluzione sono sfumate: tolleranza = spessore
    dA=cv2.distanceTransform(1-A,cv2.DIST_L2,5); dB=cv2.distanceTransform(1-B,cv2.DIST_L2,5)
    d1080=min(1440/w,830/h)   # px 1080p per px originale
    k=d1080/S                 # px a 4x -> px a 1080p
    s2r=(dB[A>0])*k; r2s=(dA[B>0])*k
    def st(v): return dict(p50=round(float(np.percentile(v,50)),2),p95=round(float(np.percentile(v,95)),2),p99=round(float(np.percentile(v,99)),2),oltre_1_5=round(float((v>1.5).mean()*100),2),oltre_2=round(float((v>2).mean()*100),2)) if len(v) else {}
    res=dict(fig=n,px_orig=[w,h],scala_1080p=round(d1080,3),originale_verso_svg=st(s2r),svg_verso_originale=st(r2s),n_testi=len(texts),n_foto=len(imgs),chiusura=CLOSE,soglia_inchiostro=INK)
    diff=np.full(up.shape,255,np.uint8); diff[(A>0)&(dB>1.5/k)]=(0,0,255); diff[(B>0)&(dA>1.5/k)]=(255,0,0); diff[(A>0)&(B>0)]=(190,190,190)
    cv2.imwrite(f'{OUT}/{n}_diff.png',cv2.resize(diff,None,fx=0.5,fy=0.5,interpolation=cv2.INTER_AREA))
    json.dump(dict(testi=[t['t'] for t in texts],boxes=texts),open(f'{OUT}/{n}_text.json','w'),ensure_ascii=False,indent=0)
    json.dump(res,open(f'{OUT}/{n}_misure.json','w'),indent=1); print(json.dumps(res,ensure_ascii=False))
if __name__=='__main__':
    for n in sys.argv[1:]: run(n)
