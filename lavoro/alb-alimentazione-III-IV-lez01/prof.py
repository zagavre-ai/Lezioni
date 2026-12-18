# -*- coding: utf-8 -*-
# Costruisce i tratti della prof: stati PNG (slide) + tondo + audio. Un file video-muto e un wav per argomento.
import os, sys, json, subprocess, shutil
sys.path.insert(0, '/tmp/w/eng')
import spec, slides
from PIL import Image

W = '/tmp/w'
OUT = f'{W}/pezzi'; os.makedirs(OUT, exist_ok=True)
SRC = f'{W}/mat/video.mp4'
BOUND = {0: (1.9, 50.25), 1: (50.25, 210.78), 2: (210.78, 516.84), 3: (516.84, 1084.66), 4: (1084.66, 1768.17),
         5: (1768.17, 2346.61), 6: (2346.61, 2905.33), 7: (2905.33, 3434.17), 8: (3434.17, 3661.30)}
FADE = 0.3

def tagli_pause():
    S = json.load(open(f'{W}/sil.json'))
    return [(a + 0.3, b - 0.3) for a, b in S if b - a >= 1.2]   # rimuove l'interno, tiene 0,6 s

def keeps(a, b, cuts):
    segs = []; t = a
    for c0, c1 in cuts:
        if c0 > a and c1 < b:
            segs.append((t, c0)); t = c1
    segs.append((t, b)); return segs

def mapper(segs):
    """tempo sorgente -> tempo di uscita"""
    tab = []; acc = 0.0
    for s, e in segs: tab.append((s, e, acc)); acc += e - s
    def f(t):
        for s, e, o in tab:
            if t <= e: return o + max(0.0, t - s)
        return acc
    return f, acc

def blend_frames(pa, pb, n, tag, d):
    A = Image.open(pa).convert('RGB'); B = Image.open(pb).convert('RGB'); fs = []
    for i in range(1, n + 1):
        f = f'{d}/{tag}_x{i:02d}.png'
        Image.blend(A, B, i / (n + 1)).save(f); fs.append(f)
    return fs

def build_states(arg):
    """Rende le PNG di stato per l'argomento e restituisce [(t_sorgente, png)] ordinato."""
    d = f'{ST}/a{arg}'; os.makedirs(d, exist_ok=True)
    sl = [x for x in spec.S if x[0] == arg]
    items = []; ev = []
    a0, b0 = BOUND[arg]
    for si, (ar, tit, lay, im, cards, kw) in enumerate(sl):
        pag = PAG[(arg, si)]
        imf = (im + '.png') if im else None
        first = cards[0][0]
        for k in range(-1 if si == 0 else 0, len(cards)):
            name = f's{si:02d}_{k+1}'
            items.append((name, slides.slide_html(ar, tit, lay, imf, cards, kw, k, pag)))
            if k == -1: t = a0
            elif k == 0: t = (a0 if si == 0 and False else first - 0.7) if si > 0 else first - 0.2
            else: t = cards[k][0] - 0.2
            ev.append((t, f'{d}/{name}.png'))
    slides.render_states(items, d)
    ev.sort()
    return ev

ST = slides.ST
PAG = {}

def numera(parte):
    """numero di pagina per ogni slide della prof (condiviso con dispensa e video)"""
    global PAG
    p = 1
    return p

def stretch(arg, ev, outbase):
    a, b = BOUND[arg]
    cuts = tagli_pause()
    segs = keeps(a, b, cuts); f, dur = mapper(segs)
    # sequenza immagini con dissolvenze di 0,25 s
    d = f'{ST}/a{arg}/seq'; os.makedirs(d, exist_ok=True)
    times = [(f(max(t, a)), png) for t, png in ev]
    times[0] = (0.0, times[0][1])
    lines = []; last_t = 0.0
    seq = []   # (png, durata)
    fps = 30; X = 8
    cur_png, cur_t = times[0][1], 0.0
    for i in range(1, len(times)):
        t, png = times[i]
        tt = max(t, cur_t + 0.5)
        hold = tt - cur_t - X / fps
        if hold < 0: hold = 0
        seq.append((cur_png, hold))
        fr = blend_frames(cur_png, png, X, f'b{i:03d}', d)
        for x in fr: seq.append((x, 1 / fps))
        cur_png, cur_t = png, tt
    seq.append((cur_png, max(0.1, dur - cur_t + 0.2)))
    lst = f'{d}/lista.txt'
    with open(lst, 'w') as fh:
        for png, du in seq:
            fh.write(f"file '{png}'\nduration {du:.4f}\n")
        fh.write(f"file '{seq[-1][0]}'\n")
    # filtro: tratti video e audio
    vf = []; af = []
    for j, (s, e) in enumerate(segs):
        vf.append(f"[1:v]trim=start={s:.3f}:end={e:.3f},setpts=PTS-STARTPTS[v{j}]")
        af.append(f"[1:a]atrim=start={s:.3f}:end={e:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st={max(0, e-s-0.03):.3f}:d=0.03[a{j}]")
    n = len(segs)
    fc = ';'.join(vf + af) + ';' + ''.join(f'[v{j}]' for j in range(n)) + f'concat=n={n}:v=1:a=0[vc];' \
        + ''.join(f'[a{j}]' for j in range(n)) + f'concat=n={n}:v=0:a=1[ac];' \
        + "[vc]crop=88:88:1172.5:612,scale=280:280:flags=lanczos,hqdn3d=2:2:3:3,eq=contrast=1.05:saturation=1.06:brightness=0.01,unsharp=5:5:0.9:3:3:0.0,format=yuva420p," \
          "geq=lum='lum(X,Y)':cb='cb(X,Y)':cr='cr(X,Y)':a='if(lte(hypot(X-139.5,Y-139.5),138),255,0)'[face];" \
        + "[0:v]fps=30,format=yuv420p[bg];[bg][face]overlay=1530:130:format=auto[o1];[o1][2:v]overlay=1524:124,format=yuv420p[ov];" \
        + f"[ov]fade=t=in:st=0:d={FADE}:color=white,fade=t=out:st={dur-FADE:.3f}:d={FADE}:color=white[vout];" \
        + "[ac]highpass=f=80,afftdn=nr=6:nf=-45,aresample=48000[aout]"
    cmd = ['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-i', SRC, '-loop', '1', '-i', f'{W}/ring.png',
           '-filter_complex', fc, '-map', '[vout]', '-map', '[aout]', '-t', f'{dur:.3f}',
           '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-pix_fmt', 'yuv420p', '-r', '30',
           '-c:a', 'pcm_s16le', '-ar', '48000', f'{outbase}.mkv']
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode: print(r.stderr[-1500:]); raise SystemExit(1)
    return dur

def make_ring():
    from PIL import ImageDraw
    S = 292; im = Image.new('RGBA', (S * 4, S * 4), (0, 0, 0, 0)); dr = ImageDraw.Draw(im)
    dr.ellipse((0, 0, S * 4 - 1, S * 4 - 1), outline=(255, 230, 0, 255), width=6 * 4)
    im.resize((S, S), Image.LANCZOS).save(f'{W}/ring.png')

if __name__ == '__main__':
    make_ring()
    import glob
    # numerazione pagine: ordine di apparizione nella Parte (qui provvisoria, riscritta da assembla)
    pag = json.load(open(f'{W}/pagine.json')) if os.path.exists(f'{W}/pagine.json') else {}
    for arg in [int(x) for x in sys.argv[1:]]:
        n = len([x for x in spec.S if x[0] == arg]) if arg else 0
        for si in range(n): PAG[(arg, si)] = pag.get(f'{arg}.{si}', si + 1)
        ev = build_states(arg) if arg else [(BOUND[0][0], f'{W}/states/cover_prof.png')]
        dur = stretch(arg, ev, f'{OUT}/prof_a{arg}')
        json.dump({'durata': dur}, open(f'{OUT}/prof_a{arg}.json', 'w'))
        print('argomento', arg, 'durata', round(dur, 1), flush=True)
