#!/usr/bin/env python3
"""schede.py DIR : passo_00_vuota.png di ogni mappa (solo titolo e legenda) e schede scheda_SPG.png / scheda_FIN.png (elenco delle domande)."""
import sys, json, os, html
sys.argv = [sys.argv[0], sys.argv[1]]; Q = os.path.dirname(os.path.abspath(__file__)); D = os.path.abspath(sys.argv[1])
src = open(f'{Q}/render_mappa.py').read().rsplit('main()', 1)[0]; __file__ = f'{Q}/render_mappa.py'; exec(src)
S = {i: json.load(open(f'{Q}/spec/mappa_{i}.json')) for i in range(1, 6)}
def scheda(et, tit, ns):
    c = ''.join(f'<div style="border:3px solid #C9D3E6;border-radius:16px;background:#F5F7FB;padding:20px 32px;margin-bottom:20px;font-size:40px;font-weight:600;line-height:1.2;box-shadow:0 6px 14px rgba(40,50,80,.14)">{html.escape(S[n]["titolo"])}</div>' for n in ns)
    return f'''<!doctype html><meta charset=utf-8><style>{css()}*{{box-sizing:border-box;margin:0}}body{{width:1920px;height:1080px;background:#fff;font-family:Figtree;color:{NOTTE};padding:46px 60px;position:relative}}</style>
<div style="font-weight:700;font-size:26px;letter-spacing:4px;color:#2060AF;border-bottom:2px solid #C9D3E6;padding-bottom:16px">{et}</div>
<h1 style="font-family:'Bricolage Grotesque';font-weight:800;font-size:68px;color:#2060AF;margin:34px 0 44px">{tit}</h1>{c}
<div style="position:absolute;left:60px;bottom:26px;font-weight:700;font-size:21px;letter-spacing:.8px;color:#2060AF">TECNOLOGIE DEI MATERIALI E DEI PROCESSI PRODUTTIVI E ORGANIZZATIVI DELLA MODA</div>'''
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/opt/pw-browsers/chromium'); pg = b.new_page(viewport={'width': 1920, 'height': 1080})
    def shot(h, f):
        open(f'{D}/_t.html', 'w').write(h); pg.goto(f'file://{D}/_t.html'); pg.wait_for_timeout(200); pg.screenshot(path=f)
    for i in S: shot(pagina(S[i], [], [], 34), f'{D}/m{i}/passo_00_vuota.png')
    shot(scheda('RIPASSO DELLA PRIMA PARTE', 'Le mappe della prima parte', [1, 2]), f'{D}/scheda_SPG.png')
    shot(scheda('RIPASSO FINALE', 'Le mappe di tutta la lezione', [1, 2, 3, 4, 5]), f'{D}/scheda_FIN.png')
    b.close(); os.remove(f'{D}/_t.html')
