# -*- coding: utf-8 -*-
# Motore di resa: pagina HTML con render(t) -> mp4 muto (solo i fotogrammi che cambiano vengono ripresi di nuovo).
import json, os, subprocess, sys, io
from playwright.sync_api import sync_playwright
BASE = os.path.dirname(os.path.abspath(__file__))
def _pw():
    p = sync_playwright().start(); br = p.chromium.launch(executable_path='/opt/pw-browsers/chromium', args=['--no-sandbox']); return p, br
def misura_card(htmls, larghezza=1290):
    """altezze in px di una lista di html-card (testo 40px)"""
    p, br = _pw(); pg = br.new_page(viewport={'width': 1920, 'height': 1080})
    pg.goto('file://' + BASE + '/html/vuota.html'); pg.evaluate("Promise.all([document.fonts.load('400 40px Fig'),document.fonts.load('700 40px FigB')])"); pg.wait_for_timeout(400)
    h = pg.evaluate("""([L,w])=>L.map(x=>{const d=document.createElement('div');d.className='card';d.style.cssText='position:absolute;left:0;top:0;opacity:1;width:'+w+'px';d.innerHTML=x+'<div class=dot></div>';document.body.appendChild(d);const r=d.offsetHeight;d.remove();return r})""", [htmls, larghezza])
    br.close(); p.stop(); return h
def rendi(html, durata, out, eventi=None, continuo=False, fps=30, finestra=(0.1, 1.1), png_finale=None, jpg=True):
    """html: percorso; eventi: tempi in cui qualcosa cambia (animazione di ~1 s); continuo: ogni fotogramma cambia"""
    n = int(round(durata * fps)); anim = set()
    if not continuo and eventi is not None:
        for e in eventi:
            for i in range(max(0, int((e - finestra[0]) * fps)), min(n, int((e + finestra[1]) * fps) + 2)): anim.add(i)
    p, br = _pw(); pg = br.new_page(viewport={'width': 1920, 'height': 1080})
    pg.goto('file://' + html); pg.wait_for_timeout(500)
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'image2pipe', '-framerate', str(fps), '-c:v', 'mjpeg' if jpg else 'png', '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '17', '-pix_fmt', 'yuv420p', '-r', str(fps), out], stdin=subprocess.PIPE)
    last = None
    for i in range(n):
        if continuo or eventi is None or i in anim or last is None or i == 0:
            pg.evaluate(f"render({i/fps})")
            last = pg.screenshot(type='jpeg', quality=93) if jpg else pg.screenshot(type='png')
        ff.stdin.write(last)
    ff.stdin.close(); ff.wait()
    if png_finale:
        for nome, t in png_finale.items():
            pg.evaluate(f"render({t})"); pg.screenshot(path=nome)
    br.close(); p.stop()
    return n / fps
def png(html, tempi, nomi):
    p, br = _pw(); pg = br.new_page(viewport={'width': 1920, 'height': 1080}); pg.goto('file://' + html); pg.wait_for_timeout(500)
    for t, nm in zip(tempi, nomi):
        pg.evaluate(f"render({t})"); pg.screenshot(path=nm)
        open(nm.replace('.png', '.txt'), 'w', encoding='utf-8').write(pg.evaluate("document.body.innerText"))
    br.close(); p.stop()
