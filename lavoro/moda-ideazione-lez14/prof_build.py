import sys, os, json, subprocess, numpy as np
sys.path.insert(0, '/tmp/w/prod')
from lib import *
import contenuto_prof as CP
from PIL import Image, ImageDraw
ORIG48 = W + 'orig48.wav'
_x = None
def _audio():
    global _x
    if _x is None: _x = np.frombuffer(sh(['ffmpeg', '-v', 'error', '-i', ORIG48, '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], text=False).stdout if False else subprocess.run(['ffmpeg', '-v', 'error', '-i', ORIG48, '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], capture_output=True).stdout, np.float32)
    return _x
def quiet(a, b):
    x = _audio(); sr = 16000; w = int(0.12 * sr); h = int(0.02 * sr)
    i0 = int(a * sr); i1 = int(b * sr) - w
    if i1 <= i0: return (a + b) / 2
    best = None
    for i in range(i0, i1, h):
        e = float((x[i:i + w] ** 2).mean())
        if best is None or e < best[0]: best = (e, i)
    return round((best[1] + w / 2) / sr, 3)
def seg_end(i): return TR[i]['fine']
def seg_start(i): return TR[i]['inizio']
def cut_after(i):
    """punto di taglio fra la frase i e la i+1: nella pausa piu' silenziosa, mai dentro la frase"""
    if i < 0: return max(0.0, seg_start(0) - 0.3)
    if i >= len(TR) - 1: return min(2208.4, seg_end(i) + 0.8)
    e, s = seg_end(i), seg_start(i + 1)
    lo, hi = e + 0.10, s - 0.10
    if hi - lo < 0.05: return round((e + s) / 2, 3)
    return quiet(lo, hi)
def placeholder_fig(nome):
    f = P + f'ph/{nome}.png'
    if not os.path.exists(f):
        im = Image.new('RGB', (720, 1040), (246, 244, 238)); d = ImageDraw.Draw(im)
        d.rounded_rectangle((20, 20, 700, 1020), 30, outline=(200, 190, 170), width=6); d.text((220, 500), 'acquerello in arrivo', fill=(150, 140, 120)); im.save(f)
    return f
def fig_path(f):
    if f.startswith('FIG:'):
        n = f[4:]; r = P + f'img/{n}.png'
        return r if os.path.exists(r) else placeholder_fig(n)
    return f
def piece_times(p):
    a = cut_after(p['segs'][0] - 1); b = cut_after(p['segs'][1])
    return a, b
PAD = 0.35
def prof_data(p, page0):
    a, b = piece_times(p); ca, cb = C(a), C(b); D = cb - ca
    sl = []
    for si, s in enumerate(p['slides']):
        cards = []
        for c in s['cards']:
            t = max(0.2, C(seg_t(c['seg'], c['frac'])) - ca); cards.append(dict(t0=round(t + PAD, 2), kw=c['kw'], html=c['html']))
        for i in range(1, len(cards)):
            if cards[i]['t0'] < cards[i - 1]['t0'] + 1.0: cards[i]['t0'] = round(cards[i - 1]['t0'] + 1.0, 2)
        t0 = 0.0 if si == 0 else max(0.0, cards[0]['t0'] - 0.4)
        imgs = []
        for im in s.get('imgs', []):
            t = max(0.3, C(seg_t(im['seg'], im['frac'])) - ca); imgs.append(dict(src='file://' + fig_path(im['f']), w=im['w'], h=im['h'], t0=round(t + PAD, 2), cap=im.get('cap')))
        sl.append(dict(k=s['k'], title=s['title'], cards=cards, imgs=imgs, t0=round(t0, 2), page=page0 + si, cw=s.get('cw', 800)))
    for si in range(len(sl)): sl[si]['t1'] = sl[si + 1]['t0'] if si + 1 < len(sl) else round(D + 2 * PAD + 2, 2)
    return dict(type='prof', slides=sl), a, b, ca, cb, D
def build_piece(p, page0):
    data, a, b, ca, cb, D = prof_data(p, page0)
    out = SEG + p['id'] + '.mkv'
    vid = SEG + p['id'] + '_scena.mp4'
    render_video(data, D + 2 * PAD, vid)
    r = sh(['ffmpeg', '-v', 'error', '-y', '-i', vid, '-ss', f'{ca:.3f}', '-t', f'{D:.3f}', '-i', P + 'prof_tondo.mkv', '-i', P + 'mask.png',
            '-filter_complex', f'[1:v]tpad=start_mode=clone:start_duration={PAD}:stop_mode=clone:stop_duration={PAD},format=yuv420p[a];[2:v]format=gray[m];[a]format=yuva420p[a2];[a2][m]alphamerge[tr];[0:v][tr]overlay=1480:120:format=auto,format=yuv420p[V];[1:a]adelay={int(PAD*1000)}|{int(PAD*1000)},apad=pad_dur={PAD}[A]',
            '-map', '[V]', '-map', '[A]', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '15', '-r', '30', '-c:a', 'pcm_s16le', '-ar', '48000', '-t', f'{D + 2 * PAD:.3f}', out])
    if r.returncode: raise RuntimeError(r.stderr[-800:])
    return dict(id=p['id'], file=out, durata=D + 2 * PAD, a=a, b=b, ca=ca, cb=cb, npages=len(p['slides']))
if __name__ == '__main__':
    ids = sys.argv[1:]
    pg = 1
    for p in CP.PEZZI:
        if p['id'] in ids:
            r = build_piece(p, pg); print(r)
        pg += len(p['slides'])
