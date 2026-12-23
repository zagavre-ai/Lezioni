# -*- coding: utf-8 -*-
# Rende un pezzo della prof: slide a card + tondo ripulito + audio pulito. uso: python3 pezzo.py D1a
import sys, os, json, subprocess, numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright
from dati import P
from parole import words
from slidehtml import pagina
SRC = "/work/mat/Lezione 14/Lezione 14 - Sicurezza sul lavoro.mp4"
OUT = '/work/lez/pezzi'; os.makedirs(OUT, exist_ok=True)
W, d = words()
FPS = 30; LEAD = 0.45; TAIL = 0.55; TR = 0.4
CD = 278; CX, CY = 1536, 110     # tondo
IMG = {k: f'/work/lez/img_{k}.png' for k in ('org', 'albero', 'allerg')}
ZOOM = {'q1': (1.9, 30, 22), 'q2': (1.9, 30, 40), 'q3': (1.9, 75, 40)}

def keep_ranges(a, b):
    segs = [s for s in d if s['fine'] > a - 0.5 and s['inizio'] < b + 0.5]
    R = []; cur = max(0, a - 0.15 if False else a)
    start = a
    for s1, s2 in zip(segs, segs[1:]):
        gap = s2['inizio'] - s1['fine']
        if gap > 1.2 and s1['testo'].rstrip()[-1:] in '.?!' and s1['fine'] > a and s2['inizio'] < b:
            R.append([start, s1['fine'] + 0.3]); start = s2['inizio'] - 0.3
    R.append([start, b]); return R

def tout(R, s):
    acc = 0
    for x, y in R:
        if s < x: return acc
        if s <= y: return acc + s - x
        acc += y - x
    return acc

def main(nome):
    p = P[nome]; a, b = p['a'], p['b']
    R = keep_ranges(a, b); dur = sum(y - x for x, y in R)
    N = int((LEAD + dur + TAIL) * FPS)
    print(nome, 'intervalli', [(round(x,1), round(y,1)) for x,y in R], 'dur', round(dur,1), 'frames', N, flush=True)
    # --- stati
    pg0 = 0
    prog = json.load(open('/work/lez/pagine.json')) if os.path.exists('/work/lez/pagine.json') else {}
    pageno = prog.get(nome, 1)
    ev = []   # (t_out, chiave stato)
    states = {}
    for si, sl in enumerate(p['slides']):
        pno = pageno + si
        if sl.get('cover'):
            states[(0,'cov')] = dict(sl=sl, pno=1, active=-1, shown=0, cover=True); ev.append((0.0, (0,'cov'))); continue
        if sl.get('img'):
            t0 = tout(R, sl['imgt'])
            zs = sl.get('zoom') or [(sl['imgt'], None)]
            for zt, zk in zs:
                key = (si, 'img', zk); states[key] = dict(sl=sl, pno=pno, active=-1, shown=0, img=IMG[sl['img']], zoom=ZOOM.get(zk))
                ev.append((tout(R, zt), key))
            continue
        for ci, c in enumerate(sl['cards']):
            key = (si, ci); states[key] = dict(sl=sl, pno=pno, active=ci, shown=ci + 1)
            ev.append((tout(R, c[0]) if (si or ci) else 0.0, key))
        if si == 0:
            k0 = (0, 'pre'); states[k0] = dict(sl=sl, pno=pno, active=-1, shown=0); ev.insert(0, (0.0, k0))
    ev.sort(key=lambda e: e[0])
    ev = [(0.0 if i == 0 else t, k) for i, (t, k) in enumerate(ev)]
    # --- immagini degli stati
    arr = {}
    with sync_playwright() as pw:
        br = pw.chromium.launch(executable_path='/opt/pw-browsers/chromium'); pgx = br.new_page(viewport={'width': 1920, 'height': 1080})
        for key, st in states.items():
            if st.get('cover'):
                pgx.goto('file:///work/lez/scene.html'); pgx.wait_for_timeout(300)
                from scenes_cov import COV
                pgx.evaluate(f"setSteps([],{json.dumps(COV)},10)"); pgx.wait_for_timeout(300); pgx.evaluate('render(99)'); pgx.wait_for_timeout(200)
                pgx.screenshot(path='/tmp/_s.png'); arr[key] = np.asarray(Image.open('/tmp/_s.png').convert('RGB')).copy(); continue
            open('/tmp/_p.html','w').write(pagina(st['sl'], st['pno'], st['active'], st['shown'], st.get('img'), st.get('zoom')))
            pgx.goto('file:///tmp/_p.html'); pgx.wait_for_timeout(300)
            ov = pgx.evaluate("(()=>{const c=document.getElementById('cards');return c.getBoundingClientRect().bottom})()")
            if ov > 1030 and not st.get('img'): print('!! OVERFLOW', nome, key, ov, flush=True)
            pgx.screenshot(path='/tmp/_s.png'); arr[key] = np.asarray(Image.open('/tmp/_s.png').convert('RGB')).copy()
            if key == ev[min(3, len(ev)-1)][1]: Image.open('/tmp/_s.png').save(f'{OUT}/{nome}_prova.png')
        br.close()
    # --- tondo: video ripulito
    sel = '+'.join(f'between(t,{x:.3f},{y:.3f})' for x, y in R)
    vf = (f"select='{sel}',setpts=N/{FPS}/TB,crop=58:58:781:409,scale={CD}:{CD}:flags=lanczos,"
          f"unsharp=5:5:0.7:5:5:0,hqdn3d=1.5:1.5:3:3,eq=contrast=1.06:saturation=1.08:brightness=0.01,format=rgb24")
    dec = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', SRC, '-an', '-vf', vf, '-r', str(FPS), '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
    # --- audio
    asel = '+'.join(f'between(t,{x:.3f},{y:.3f})' for x, y in R)
    wav = f'{OUT}/{nome}.wav'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', SRC, '-vn', '-ac', '1', '-af',
        f"aselect='{asel}',asetpts=N/SR/TB,highpass=f=80,afftdn=nr=8:nf=-45,volume=0.8dB,alimiter=limit=0.85:level=disabled,"
        f"adelay={int(LEAD*1000)},apad=whole_dur={N/FPS:.3f}", '-ar', '48000', wav], check=True)
    # --- maschera tonda
    yy, xx = np.mgrid[0:CD, 0:CD]; r = np.hypot(xx - CD/2 + .5, yy - CD/2 + .5)
    mask = np.clip((CD/2 - 5 - r) * 1.0 + .5, 0, 1)[..., None]
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1920x1080', '-r', str(FPS), '-i', '-',
        '-i', wav, '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '14', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-shortest', f'{OUT}/{nome}.mp4'], stdin=subprocess.PIPE)
    fs = CD * CD * 3; last = None; first = None
    prev_key = None; prev_arr = None; cur_i = 0
    for f in range(N):
        t = f / FPS
        raw = dec.stdout.read(fs) if f >= int(LEAD * FPS) else b''
        if len(raw) == fs: last = np.frombuffer(raw, np.uint8).reshape(CD, CD, 3)
        if first is None and last is not None: first = last
        circ = last if last is not None else None
        tt = max(0.0, t - LEAD)
        while cur_i + 1 < len(ev) and ev[cur_i + 1][0] <= tt: cur_i += 1
        key = ev[cur_i][1]; base = arr[key]
        if cur_i > 0 and tt - ev[cur_i][0] < TR:
            k = (tt - ev[cur_i][0]) / TR; k = k * k * (3 - 2 * k)
            base = (arr[ev[cur_i - 1][1]].astype(np.float32) * (1 - k) + base.astype(np.float32) * k).astype(np.uint8)
        fr = base.copy()
        c = circ if circ is not None else first
        if c is None: c = np.full((CD, CD, 3), 235, np.uint8)
        reg = fr[CY:CY + CD, CX:CX + CD].astype(np.float32)
        fr[CY:CY + CD, CX:CX + CD] = (reg * (1 - mask) + c.astype(np.float32) * mask).astype(np.uint8)
        enc.stdin.write(fr.tobytes())
    enc.stdin.close(); enc.wait(); dec.stdout.close(); dec.wait()
    json.dump(dict(R=R, dur=dur, N=N, lead=LEAD, ev=[[t, list(map(str, k))] for t, k in ev]), open(f'{OUT}/{nome}.json', 'w'))
    open(f'{OUT}/{nome}.ok', 'w').write('ok'); print('fatto', nome, N / FPS, flush=True)
if __name__ == '__main__': main(sys.argv[1])
