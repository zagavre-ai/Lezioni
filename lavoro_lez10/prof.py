from tpl import *
import numpy as np, scene
_E = None
def energia():
    global _E
    if _E is None:
        a = subprocess.run(['ffmpeg', '-v', 'error', '-i', SRC, '-vn', '-ac', '1', '-ar', '16000', '-f', 's16le', '-'], capture_output=True, check=True).stdout
        x = np.frombuffer(a, np.int16).astype(np.float32) / 32768
        n = len(x) // 160
        _E = 10 * np.log10(np.mean(x[:n * 160].reshape(n, 160) ** 2, 1) + 1e-10)
    return _E
def minimo(t0, t1):
    e = energia(); i0, i1 = int(t0 * 100), max(int(t0 * 100) + 1, int(t1 * 100))
    return (i0 + int(np.argmin(e[i0:i1]))) / 100
def tagli_scena(a, b):
    """intervalli sorgente di una scena: bordi nelle pause più silenziose, interiezioni tolte, pause lunghe accorciate"""
    s = minimo(max(0, a - 0.45), a) ; s = max(s, a - 0.45)
    en = minimo(b, b + 0.6); en = min(en, b + 0.6)
    iv = [(s, en)]
    # interiezioni
    for c0, c1 in scene.CUT:
        out = []
        for x, y in iv:
            if c1 <= x or c0 >= y: out.append((x, y)); continue
            if c0 > x: out.append((x, c0))
            if c1 < y: out.append((c1, y))
        iv = out
    # pause lunghe (> 1.8 s sotto -42 dB): tenute a ~1 s
    e = energia(); res = []
    for x, y in iv:
        i = int(x * 100); j = int(y * 100); k = i; cur = x
        while k < j:
            if e[k] < -42:
                m = k
                while m < j and e[m] < -42: m += 1
                if (m - k) > 180:
                    res.append((cur, k / 100 + 0.5)); cur = m / 100 - 0.5
                k = m
            else: k += 1
        res.append((cur, y))
    return [(x, y) for x, y in res if y - x > 0.2]

def cam_filter(i, tag):
    return (f"[0:v]crop=184:138:873:343,scale=412:309:flags=lanczos,unsharp=5:5:0.5,eq=contrast=1.04:saturation=1.05,format=yuva420p[{tag}]")

_mask = f'{IMG}/mask.png'
def mask():
    if not os.path.exists(_mask):
        from PIL import Image, ImageDraw
        m = Image.new('L', (412, 309), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, 411, 308), 18, fill=255); m.save(_mask)
    return _mask

def pezzo_prof(argn, out, kick):
    sc = [s for s in scene.T if s['arg'] == argn]
    pg0 = 2 + sum(1 for s in scene.T if s['arg'] < argn) + 1
    ivs = []; tl = []   # tl: (scena, out_start, out_end)
    t = 0.0
    for s in sc:
        r = tagli_scena(s['a'], s['b'])
        s['_iv'] = r; s['_o0'] = t
        # mappa tempo sorgente -> tempo uscita
        s['_map'] = []
        for x, y in r:
            s['_map'].append((x, y, t)); t += y - x
        s['_o1'] = t; ivs += r
    def to_out(s, ts):
        for x, y, o in s['_map']:
            if ts <= y: return o + max(0, min(ts, y) - x) if ts >= x else o
        return s['_o1']
    # stati delle slide
    stati = []; ev = []
    for si, s in enumerate(sc):
        pg = pg0 + sum(1 for q in scene.T if q['tag'] < s['tag'] and False)  # numerazione sotto
        acc = sorted(s['acc'])
        pts = [(s['_o0'] if i == 0 else to_out(s, ta), ci) for i, (ta, ci) in enumerate(acc)]
        pts[0] = (s['_o0'], pts[0][1])
        for i, (o, ci) in enumerate(pts):
            o_end = pts[i + 1][0] if i + 1 < len(pts) else s['_o1']
            f = f"{IMG}/{s['tag']}_{ci}.png"
            if not os.path.exists(f):
                idx = scene.T.index(s)
                slide(f"ARGOMENTO {argn:02d}", s['titolo'], s['cards'], ci if ci >= 0 else None, 3 + idx, f)
            if o_end - o > 0.02: ev.append((f, o_end - o))
    # fonde stati consecutivi con lo stesso png
    for f, d in ev:
        if stati and stati[-1][0] == f: stati[-1] = (f, stati[-1][1] + d)
        else: stati.append((f, d))
    tot = t
    bg = out + '.bg.mp4'; stati_a_video(stati, bg)
    render_prof(ivs, bg, tot, out)
    return sc, tot
def render_prof(ivs, bg, tot, out):
    tot = fr(tot)
    n = len(ivs); fc = ''; vs = ''; as_ = ''
    for i, (x, y) in enumerate(ivs):
        fc += f"[0:v]trim={x:.3f}:{y:.3f},setpts=PTS-STARTPTS[v{i}];[0:a]atrim={x:.3f}:{y:.3f},asetpts=PTS-STARTPTS[a{i}];"
        vs += f'[v{i}]'; as_ += f'[a{i}]'
    fc += f"{vs}concat=n={n}:v=1:a=0[vv];{as_}concat=n={n}:v=0:a=1[aa];"
    fc += "[vv]crop=184:138:873:343,scale=412:309:flags=lanczos,unsharp=5:5:0.5,eq=contrast=1.04:saturation=1.05,fps=30,format=yuva420p[cam];[2:v]format=gray[mk];[cam][mk]alphamerge[camm];"
    fc += "[1:v][camm]overlay=1428:148:format=auto,fade=t=in:st=0:d=0.4:color=0x0B1530,fade=t=out:st=%.3f:d=0.4:color=0x0B1530,format=yuv420p[vo];" % (tot - 0.4)
    fc += "[aa]highpass=f=80,afftdn=nr=6:nf=-45,aresample=48000,aformat=channel_layouts=stereo,apad,atrim=0:%.3f,afade=t=in:d=0.03,afade=t=out:st=%.3f:d=0.04[ao]" % (tot, tot - 0.04)
    sh(['ffmpeg', '-y', '-v', 'error', '-i', SRC, '-i', bg, '-i', mask(), '-filter_complex', fc] + out2('[vo]', '[ao]', tot, out))
