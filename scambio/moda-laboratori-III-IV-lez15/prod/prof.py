# Pezzi della prof: tagli nelle pause, pause > 1,2 s portate a 0,6 s tra due frasi, card sincronizzate, tondo ripulito.
import json, os, re, sys, wave, math
import numpy as np
sys.path.insert(0, '/home/user/w/prod')
import frasi as F
from engine import *
L = '/home/user/w/lav'; PR = '/home/user/w/prod'; OUT = '/home/user/w/out'
os.makedirs(OUT, exist_ok=True)
SEGS = json.load(open(f'{L}/trasc.json'))
norm = lambda s: re.sub(r'[^a-z0-9àèéìòù]', '', s.lower())

def leggi_wav(p):
    w = wave.open(p); n = w.getnframes(); x = np.frombuffer(w.readframes(n), np.int16).astype(np.float32) / 32768; return x, w.getframerate()
X, SR = leggi_wav(f'{L}/prof_pulito.wav')
Xo, _ = leggi_wav(f'{L}/prof_orig.wav')
RMS = np.sqrt(np.convolve(X ** 2, np.ones(480) / 480, 'same'))  # 10 ms

def tok_text(seg):
    s = ''; pos = []
    for t, tok in seg['parole']:
        for ch in tok: s += ch; pos.append(t)
    return s, pos

def ancora(a):
    """tempo di inizio della frase."""
    if isinstance(a, int): return SEGS[a]['inizio']
    n, frase = a.split(':', 1); n = int(n)
    s, pos = tok_text(SEGS[n]); ns = ''; idx = []
    for i, ch in enumerate(s):
        c = norm(ch)
        if c: ns += c; idx.append(i)
    q = norm(frase); k = ns.find(q)
    if k < 0: raise SystemExit(f'ancora non trovata: {a}  in «{s}»')
    return pos[idx[k]]

def quieto(lo, hi):
    """istante più silenzioso tra lo e hi."""
    i0 = int(lo * SR); i1 = max(i0 + 1, int(hi * SR)); k = int(np.argmin(RMS[i0:i1:48])) * 48
    return (i0 + k) / SR

def taglio_iniziale(seg_i, target_pre=0.15):
    """punto di taglio prima della frase che comincia al segmento seg_i."""
    a = SEGS[seg_i]['inizio']; prev = SEGS[seg_i - 1]['fine'] if seg_i > 0 else 0.0
    if a - prev < 0.35: return (a + prev) / 2
    lo = max(prev + 0.05, a - 0.35); hi = a - target_pre
    return quieto(lo, max(lo + 0.02, hi)) if hi > lo else (a - target_pre)

def taglio_finale(seg_i):
    """punto di taglio dopo l'ultimo segmento seg_i: subito prima della frase che segue (0,15 s)."""
    b = SEGS[seg_i]['fine']; nxt = SEGS[seg_i + 1]['inizio'] if seg_i + 1 < len(SEGS) else b + 1.0
    if nxt - b < 0.35: return (b + nxt) / 2
    lo = b + 0.05; hi = max(lo + 0.02, nxt - 0.15)
    return quieto(lo, hi)

snap = lambda t: round(t * 30) / 30

def piano_pezzo(pid):
    pz = [p for p in F.PEZZI if p[0] == pid][0]; _, arg, (sa, sb), frasi = pz
    t_in = snap(taglio_iniziale(sa)); t_out = snap(taglio_finale(sb))
    ca = [(ancora(a), txt, a) for a, txt in frasi]
    # intervalli tenuti: si accorciano le pause > 1,2 s tra due frasi (le sole che iniziano con un segmento)
    starts_sent = {a for a, _ in frasi if isinstance(a, int)}
    cuts = []  # (da, a) da togliere
    for i in range(sa + 1, sb + 1):
        gs, ge = SEGS[i - 1]['fine'], SEGS[i]['inizio']
        if (i in starts_sent) and ge - gs > 1.2:
            cuts.append((snap(gs + 0.3), snap(ge - 0.3)))
    # i segmenti scartati (inciampi) restano fuori solo se tra due pezzi: qui tutti quelli nel pezzo sono parlato tenuto
    keep = []; cur = t_in
    for a, b in cuts:
        if b - a < 0.2: continue
        keep.append((cur, a)); cur = b
    keep.append((cur, t_out))
    # mappa tempo sorgente -> tempo pezzo
    def mp(t):
        acc = 0.0
        for a, b in keep:
            if t < a: return acc
            if t <= b: return acc + (t - a)
            acc += b - a
        return acc
    dur = sum(b - a for a, b in keep)
    cards = [(mp(t), txt, a) for t, txt, a in ca]
    return dict(id=pid, arg=arg, keep=keep, dur=dur, cards=cards, t_in=t_in, t_out=t_out, seg=(sa, sb))

def ora(txt):
    return re.sub(r'\*\*', '', txt)

def html_card(txt):
    return re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', txt)

def stima_altezza(txt, W):
    n = len(ora(txt)); cpl = (W - 66) / 20.5; return math.ceil(n / cpl) * 57 + 50

import figs
FIG = figs.FIGMAP

def slides_da_cards(piece, pagina0, argtit, fig_html):
    cards = piece['cards']; slides = []; i = 0; pag = pagina0
    while i < len(cards):
        t, txt, a = cards[i]; fg = FIG.get(str(a)); W = 860 if fg else 1320
        grp = [i]; h = stima_altezza(txt, W); j = i + 1
        while j < len(cards) and len(grp) < (2 if fg else 3):
            fj = FIG.get(str(cards[j][2]))
            if fj != fg: break
            hj = stima_altezza(cards[j][1], W)
            if h + hj + 26 > 760: break
            grp.append(j); h += hj + 26; j += 1
        kw = []
        for g in grp:
            kw += re.findall(r'\*\*(.+?)\*\*', cards[g][1])
        seen = []; [seen.append(k) for k in kw if k not in seen]
        slides.append(dict(t0=cards[grp[0]][0], cards=[dict(t0=cards[g][0], html=html_card(cards[g][1])) for g in grp],
                           kw=[k[:34] for k in seen[:5]], pagina=pag, fig=fig_html(fg) if fg else None))
        pag += 1; i = j
    for k in range(len(slides)):
        slides[k]['t1'] = slides[k + 1]['t0'] if k + 1 < len(slides) else piece['dur'] + 1
    return slides, pag

def audio_pezzo(piece, out_wav, gain_db):
    parts = []
    for a, b in piece['keep']:
        seg = X[int(round(a * SR)):int(round(b * SR))].copy()
        n = len(seg); f = int(0.02 * SR)
        seg[:f] *= np.linspace(0, 1, f); seg[-f:] *= np.linspace(1, 0, f)
        parts.append(seg)
    y = np.concatenate(parts) * (10 ** (gain_db / 20))
    w = wave.open(out_wav, 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(y, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()

def tondo_pezzo(piece, out_mp4):
    fl = [];
    for i, (a, b) in enumerate(piece['keep']):
        fl.append(f'[0:v]trim=start={a:.5f}:end={b:.5f},setpts=PTS-STARTPTS[v{i}]')
    n = len(piece['keep'])
    fc = ';'.join(fl) + ';' + ''.join(f'[v{i}]' for i in range(n)) + f'concat=n={n}:v=1:a=0,fps=30[v]'
    sh(['ffmpeg', '-v', 'error', '-y', '-i', f'{L}/tondo.mp4', '-filter_complex', fc, '-map', '[v]', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '16', out_mp4])

def maschera():
    from PIL import Image, ImageDraw
    p = f'{PR}/maschera.png'
    if not os.path.exists(p):
        S = 4; im = Image.new('L', (300 * S, 300 * S), 0); ImageDraw.Draw(im).ellipse((0, 0, 300 * S - 1, 300 * S - 1), fill=255)
        im.resize((300, 300), Image.LANCZOS).save(p)
    return p

def comporre(scena, tondo, wav, out):
    m = maschera()
    fc = '[1:v]format=gray[tv];[2:v]format=gray[m];[tv][m]blend=all_mode=multiply[g];' \
         '[1:v]format=yuv420p[c];[c][2:v]alphamerge[tc];[0:v][tc]overlay=1500:150:shortest=1[v]'
    fc = '[1:v]format=rgba[c];[2:v]format=gray[m];[c][m]alphamerge[tc];[0:v][tc]overlay=1500:150:shortest=1,format=yuv420p[v]'
    sh(['ffmpeg', '-v', 'error', '-y', '-i', scena, '-i', tondo, '-loop', '1', '-i', m, '-i', wav, '-filter_complex', fc, '-map', '[v]', '-map', '3:a',
        '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-shortest', out])
