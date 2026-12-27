"""python3 preview.py figs.fig_t3 [slug]  -> /home/user/work/figs/prev/<slug>.png (tutti i passi visibili, 1760x1640) 
Poi guarda il PNG con Read e confrontalo con l'originale della prof (img/p-PPP-NNN.png, capovolta in verticale)."""
import sys,os,importlib,fcntl
sys.path.insert(0,'/home/user/work/figs')
from playwright.sync_api import sync_playwright
mod=importlib.import_module(sys.argv[1]); want=sys.argv[2] if len(sys.argv)>2 else None
os.makedirs('/home/user/work/figs/prev',exist_ok=True)
lock=open('/tmp/preview.lock','w'); fcntl.flock(lock,fcntl.LOCK_EX)   # una sola finestra alla volta (memoria condivisa)
CSS='''@font-face{font-family:FigB;src:url(file:///root/.fonts/Figtree-Bold.ttf)}@font-face{font-family:Bri;src:url(file:///root/.fonts/BricolageGrotesque-ExtraBold.ttf)}
body{margin:0;background:#fff;font-family:FigB}.chip{margin:4px 0;padding:6px 14px;border:2px solid #CBD5E1;border-radius:10px;font:600 24px FigB;color:#0B1530}'''
with sync_playwright() as p:
    br=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--no-sandbox']); pg=br.new_page(viewport={'width':1760,'height':900})
    for F in mod.FIGS:
        if want and F['slug']!=want: continue
        steps,fr,say=F['build']()
        html=f'<style>{CSS}</style><div style="display:flex"><svg width="880" height="820" viewBox="0 0 880 820" xmlns="http://www.w3.org/2000/svg">'+''.join(x['svg'] for x in steps)+'</svg><div style="width:860px;padding:10px">'+''.join(f'<div class=chip>{i+1}. {x["chip"]}</div>' for i,x in enumerate(steps))+'</div></div>'
        open('/tmp/_prev.html','w').write(html); pg.goto('file:///tmp/_prev.html'); pg.wait_for_timeout(250)
        pg.screenshot(path=f'/home/user/work/figs/prev/{F["slug"]}.png'); print('ok',F['slug'],len(steps),'passi, voce',len(say.split()),'parole')
    br.close()
