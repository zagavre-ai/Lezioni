#!/usr/bin/env python3
"""Render PNG dei passi di una mappa: python3 mappa_render.py nome outdir  -> s0..sN.png (passo k: evidenziato il nuovo), final.png"""
import sys, os, subprocess, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mappe_def import MAPPE
FONTS = '/home/user/work/sv5/fonts'
COL = {'C': ('#FFD9C2', '#F0713F'), 'D': ('#D6EBFA', '#3E9BD6'), 'K': ('#FFF3B8', '#D9B400'),
       'E': ('#D3F1E0', '#2FAE74'), 'L': ('#E6DAF7', '#8A5CD0')}
LEG = [('C', 'concetto centrale'), ('D', 'date e sequenze'), ('K', 'parole chiave'), ('E', 'esempi e opere'), ('L', 'conseguenze')]
NOTTE, BLU = '#0B1530', '#2060AF'

def page(m, shown, hi):
    e = html.escape
    nodes = {n[0]: n for n in m['nodi']}
    s = []
    for a in m['archi']:
        if a[0] not in shown: continue
        pts = a[1]
        d = 'M' + ' L'.join(f'{x},{y}' for x, y in pts)
        s.append(f'<path d="{d}" fill="none" stroke="{NOTTE}" stroke-width="4" stroke-linejoin="round" marker-end="url(#ar)"/>')
    lab = ''
    for a in m['archi']:
        if a[0] in shown and a[2]:
            lx, ly = a[3]
            lab += f'<div class="lb" style="left:{lx}px;top:{ly}px">{e(a[2])}</div>'
    box = ''
    for nid, cx, cy, w, h, t, cat, b in m['nodi']:
        if nid not in shown: continue
        fill, bor = COL[cat]
        if hi and nid in hi: fill = '#FFE600'
        box += (f'<div class="nd{" b" if b else ""}" style="left:{cx - w / 2}px;top:{cy - h / 2}px;width:{w}px;height:{h}px;'
                f'background:{fill};border:6px solid {bor}">{e(t)}</div>')
    leg = ''.join(f'<div class="li"><i style="background:{COL[c][0]};border:4px solid {COL[c][1]}"></i>{e(t)}</div>' for c, t in LEG)
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:Fg;src:url('file://{FONTS}/Figtree-Regular.ttf');font-weight:400}}
@font-face{{font-family:Fg;src:url('file://{FONTS}/Figtree-SemiBold.ttf');font-weight:600}}
@font-face{{font-family:Fg;src:url('file://{FONTS}/Figtree-Bold.ttf');font-weight:700}}
@font-face{{font-family:Br;src:url('file://{FONTS}/BricolageGrotesque-ExtraBold.ttf');font-weight:800}}
html,body{{margin:0;width:1920px;height:1080px;background:#fff;overflow:hidden;font-family:Fg;color:{NOTTE}}}
.tt{{position:absolute;left:70px;top:60px;width:1130px;font-family:Br;font-weight:800;font-size:60px;line-height:1.08;color:{BLU}}}
.bar{{position:absolute;left:70px;top:210px;width:110px;height:8px;background:{BLU};border-radius:4px}}
.lg{{position:absolute;right:50px;top:36px;width:420px;background:#fff;border:3px solid #DDE3EE;border-radius:18px;padding:12px 18px;box-shadow:0 6px 18px rgba(11,21,48,.10)}}
.li{{display:flex;align-items:center;gap:14px;font-size:30px;font-weight:600;line-height:40px}}
.li i{{display:block;width:44px;height:26px;border-radius:7px;box-sizing:border-box}}
.nd{{position:absolute;box-sizing:border-box;border-radius:22px;display:flex;align-items:center;justify-content:center;text-align:center;
font-size:38px;line-height:1.15;font-weight:600;padding:6px 18px;box-shadow:0 6px 14px rgba(11,21,48,.12)}}
.nd.b{{font-weight:700;letter-spacing:.5px}}
.lb{{position:absolute;transform:translate(-50%,-50%);background:#fff;padding:0 12px;font-size:34px;line-height:44px;white-space:nowrap}}
svg{{position:absolute;left:0;top:0}}
</style></head><body>
<div class="tt">{e(m['titolo'])}</div><div class="bar"></div><div class="lg">{leg}</div>
<svg width="1920" height="1080"><defs><marker id="ar" markerWidth="12" markerHeight="12" refX="10" refY="6" orient="auto" markerUnits="userSpaceOnUse">
<path d="M1,1 L11,6 L1,11" fill="none" stroke="{NOTTE}" stroke-width="2.4"/></marker></defs>{''.join(s)}</svg>
{lab}{box}</body></html>'''

def shot(htmlp, png):
    subprocess.run(['nice', 'google-chrome', '--headless=new', '--no-sandbox', '--disable-gpu', '--hide-scrollbars', '--force-device-scale-factor=1',
                    '--window-size=1920,1080', '--virtual-time-budget=2000', f'--screenshot={png}', 'file://' + htmlp],
                   check=True, capture_output=True)

if __name__ == '__main__':
    nome, out = sys.argv[1], sys.argv[2]
    os.makedirs(out, exist_ok=True)
    m = MAPPE[nome]
    shown = set()
    states = [(set(), None)]
    for k, grp in enumerate(m['passi']):
        shown |= set(grp)
        nodes_in = [g for g in grp if g.startswith('n')]
        states.append((set(shown), nodes_in))
    # un passo puo avere piu nodi: evidenzia tutti i nuovi
    for k, (sh, hi) in enumerate(states):
        p = f'{out}/s{k}.html'
        pg = page(m, sh, hi)
        open(p, 'w').write(pg); shot(os.path.abspath(p), f'{os.path.abspath(out)}/s{k}.png')
    open(f'{out}/f.html', 'w').write(page(m, shown, None)); shot(os.path.abspath(f'{out}/f.html'), os.path.abspath(f'{out}/final.png'))
    print('ok', len(states))
