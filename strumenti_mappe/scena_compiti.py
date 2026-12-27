#!/usr/bin/env python3
"""Scena «Compiti» in fondo al video (dopo la sigla finale): intro blu ~3,5 s con jingle, poi un compito alla volta con il bordo giallo
(voce Kore COMPITI con le parole esatte della prof), poi la riga di chiusura a voce e sullo schermo.
Uso: python3 scena_compiti.py compiti.json voce_COMPITI.wav trascrizione.json "Materia esatta" uscita.mp4 [--lavoro cartella]
compiti.json: {"titolo":..., "esercizi":[{"testo":...}], ...}   trascrizione.json: uscita di kit/tools/trascrivi.py sulla voce
I tempi di ogni compito vengono dalla trascrizione (inizio della prima parola di ogni domanda; l'ultimo scarto è la riga di chiusura)."""
import json, os, re, subprocess, sys, unicodedata, difflib, html
from playwright.sync_api import sync_playwright
QUI = os.path.dirname(os.path.abspath(__file__)); FONT = os.path.join(QUI, '..', 'kit', 'caratteri'); SUONI = os.path.join(QUI, '..', 'kit', 'suoni')
CHIUSURA = "Svolgi i compiti qui sotto e premi Consegna: arrivano al docente nel tuo quaderno dei compiti"
def norm(s):
    s = unicodedata.normalize('NFD', s.lower()); s = ''.join(c for c in s if unicodedata.category(c) != 'Mn'); return re.sub(r'[^a-z0-9]+', ' ', s).strip()
def sh(c):
    r = subprocess.run(c, capture_output=True, text=True); assert r.returncode == 0, r.stderr[-1200:]; return r.stdout
def dur(f): return float(sh(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]))
CSS = lambda: ''.join(f"@font-face{{font-family:'{a}';src:url('file://{os.path.join(FONT,f)}');font-weight:{w}}}" for a, f, w in
    [('Bricolage Grotesque','BricolageGrotesque-ExtraBold.ttf',800),('Figtree','Figtree-Regular.ttf',400),('Figtree','Figtree-SemiBold.ttf',600),('Figtree','Figtree-Bold.ttf',700)]) + """
*{box-sizing:border-box;margin:0;padding:0}body{width:1920px;height:1080px;overflow:hidden;font-family:Figtree;color:#fff;
background:radial-gradient(ellipse 60% 70% at 78% 28%,#1E4A96 0%,#0B1530 62%) ,#0B1530;position:relative}
.logo{position:absolute;left:96px;top:70px;font:700 34px Figtree;letter-spacing:.06em;color:#fff}
.mat{position:absolute;left:96px;top:140px;font:700 26px Figtree;color:#FFE600;letter-spacing:.08em;text-transform:uppercase}
.barra{position:absolute;left:96px;width:150px;height:8px;background:#FFE600}
h1{position:absolute;left:96px;font:800 140px 'Bricolage Grotesque';color:#fff;line-height:1.05}
.n{position:absolute;left:96px;top:250px;font:700 40px Figtree;color:#FFE600}
.card{position:absolute;left:96px;right:96px;top:330px;background:#fff;color:#0B1530;border:12px solid #FFE600;border-radius:28px;padding:56px 70px;
box-shadow:0 14px 30px rgba(0,0,0,.3);font:600 52px/1.32 Figtree}
.card i{position:absolute;left:-12px;top:-12px}
.foot{position:absolute;left:0;right:0;bottom:30px;text-align:center;font:700 24px Figtree;color:#fff;opacity:.9}
"""
def pagina(tipo, mat, k=None, n=None, testo=''):
    e = html.escape; base = f"<style>{CSS()}</style><div class=logo>centro studi TELESIO</div><div class=mat>{e(mat)}</div>"
    if tipo == 'intro': return base + "<div class=barra style='top:420px'></div><h1 style='top:460px'>Compiti</h1>"
    if tipo == 'fine': return base + "<div class=n>Compiti</div><div class=card style='top:400px;font-size:58px'>Svolgi i compiti qui sotto e premi Consegna: arrivano al docente nel tuo quaderno dei compiti</div>"
    return base + f"<div class=n>Compito {k} di {n}</div><div class=card>{e(testo)}</div><div class=foot>{e(mat)}</div>"
def main():
    a = sys.argv; cj, voce, trj, mat, out = a[1:6]; lav = a[a.index('--lavoro') + 1] if '--lavoro' in a else 'lavoro_compiti'; os.makedirs(lav, exist_ok=True)
    es = [x['testo'] for x in json.load(open(cj))['esercizi']]; n = len(es); Dv = dur(voce)
    tr = json.load(open(trj)); reale, tempi = '', []
    for s in tr:
        for t, p in s['parole']:
            if p.startswith(' ') and reale and not reale.endswith(' '): reale += ' '; tempi.append(t)
            for ch in norm(p): reale += ch; tempi.append(t)
    atteso, pos = '', []
    for q in es + [CHIUSURA]: pos.append(len(atteso)); atteso += norm(q) + ' '
    mp = {}
    for x, y, m in difflib.SequenceMatcher(None, atteso, reale, autojunk=False).get_matching_blocks():
        for i in range(m): mp[x + i] = y + i
    ini = []
    for p in pos:
        q = p
        while q < len(atteso) and q not in mp: q += 1
        ini.append(tempi[mp[q]] if q in mp else None)
    ini[0] = 0.0
    # ancore sbagliate (non crescenti) -> proporzione sulle parole
    pw = [len(x.split()) for x in es + [CHIUSURA]]; tot = sum(pw)
    for i in range(1, len(ini)):
        if ini[i] is None or ini[i] < ini[i - 1] + 3.0: ini[i] = round(Dv * sum(pw[:i]) / tot, 2)
    print('inizi', ini)
    INTRO = 3.5; LEAD = 0.0
    pgs = [('intro', None, None, '')] + [('c', i + 1, n, q) for i, q in enumerate(es)] + [('fine', None, None, '')]
    durate = [INTRO] + [ini[i + 1] - ini[i] if i + 1 < len(ini) else Dv - ini[i] for i in range(n)] + [max(3.0, Dv - ini[n]) + 1.0]
    durate[-2] = ini[n] - ini[n - 1]
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path='/opt/pw-browsers/chromium', args=['--no-sandbox']); pg = b.new_page(viewport={'width': 1920, 'height': 1080})
        files = []
        for i, (tipo, k, nn, q) in enumerate(pgs):
            pg.set_content(pagina(tipo, mat, k, nn, q)); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(150)
            f = os.path.join(lav, f'c{i:02d}.png'); pg.screenshot(path=f); files.append(f)
            if tipo == 'c':
                h = pg.evaluate("document.querySelector('.card').getBoundingClientRect().bottom")
                assert h < 1060, f'compito {k}: scheda troppo alta ({h}); testo da dividere'
        b.close()
    txt = os.path.join(lav, 'c.txt')
    with open(txt, 'w') as f:
        for fl, d in zip(files, durate): f.write(f"file '{os.path.abspath(fl)}'\nduration {d:.3f}\n")
        f.write(f"file '{os.path.abspath(files[-1])}'\n")
    T = sum(durate); delay = int(INTRO * 1000) - 0  # la voce parte alla fine dell'intro
    fc = (f"[1:a]loudnorm=I=-16:TP=-1.5:LRA=7,aresample=48000,adelay={delay}|{delay}[v];[2:a]aresample=48000,volume=0.8[j];"
          f"[v][j]amix=inputs=2:normalize=0:duration=longest,atrim=0:{T:.3f},apad=whole_dur={T:.3f}[a]")
    sh(['ffmpeg', '-y', '-f', 'concat', '-safe', '0', '-i', txt, '-i', voce, '-i', os.path.join(SUONI, 'titolo.wav'), '-filter_complex', f"[0:v]fps=30,format=yuv420p[vv];{fc}",
        '-map', '[vv]', '-map', '[a]', '-t', f'{T:.3f}', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', out])
    json.dump({'inizi_compiti_nella_voce': ini, 'durate': durate}, open(os.path.join(lav, 'tempi.json'), 'w'))
    print('scritto', out, round(dur(out), 1), 's')
main()
