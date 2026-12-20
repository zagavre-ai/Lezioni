# -*- coding: utf-8 -*-
import subprocess, os, json, hashlib, numpy as np, wave
from PIL import Image
FPS = 30
def sh(cmd, **k):
    r = subprocess.run(cmd, capture_output=True, text=True, **k)
    if r.returncode: raise RuntimeError(' '.join(map(str, cmd))[:300] + '\n' + r.stderr[-1500:])
    return r
def fq(t): return round(t * FPS) / FPS
def nfr(t): return max(1, round(t * FPS))
def dur(f): return float(sh(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]).stdout)
def wavdur(f):
    with wave.open(f) as w: return w.getnframes() / w.getframerate()
def silenzio(path, d):
    sh(['ffmpeg', '-y', '-v', 'error', '-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=stereo', '-t', '%.4f' % d, '-c:a', 'pcm_s16le', path])
def audio_a_durata(src, path, d, filtro='', extra=None):
    """porta un audio a 48k stereo, esattamente d secondi (padding di silenzio o taglio)"""
    af = (filtro + ',' if filtro else '') + 'aresample=48000,apad=whole_dur=%.4f,atrim=0:%.4f' % (d, d)
    sh(['ffmpeg', '-y', '-v', 'error', '-i', src, '-af', af, '-ac', '2', '-c:a', 'pcm_s16le', path])
def blend(a, b, k, out):
    A = Image.open(a).convert('RGB'); B = Image.open(b).convert('RGB')
    Image.blend(A, B, k).save(out)
def lista_stati(stati, durata, tmp, fade=0.25):
    """stati: [(t_inizio, png)] -> scrive lista concat con dissolvenze; durata totale in secondi. Ritorna percorso lista."""
    os.makedirs(tmp, exist_ok=True)
    n = nfr(durata); righe = []; used = 0
    st = [(round(t * FPS), p) for t, p in stati]
    st[0] = (0, st[0][1])
    nf = max(2, round(fade * FPS))
    seq = []   # (png, frames)
    for i, (f0, p) in enumerate(st):
        f1 = st[i + 1][0] if i + 1 < len(st) else n
        f1 = min(f1, n)
        if f1 <= f0: continue
        hold = f1 - f0
        if i + 1 < len(st) and hold > nf + 1:
            seq.append((p, hold - nf))
            nxt = st[i + 1][1]
            for j in range(1, nf + 1):
                bp = os.path.join(tmp, 'b_%s_%s_%d.png' % (os.path.basename(p)[:-4], os.path.basename(nxt)[:-4], j))
                if not os.path.exists(bp): blend(p, nxt, j / (nf + 1), bp)
                seq.append((bp, 1))
        else:
            seq.append((p, hold))
    tot = sum(f for _, f in seq)
    if tot < n: seq.append((seq[-1][0], n - tot))
    lst = os.path.join(tmp, 'l_%s.txt' % hashlib.md5(json.dumps(seq).encode()).hexdigest()[:10])
    with open(lst, 'w') as f:
        for p, fr in seq: f.write("file '%s'\nduration %.6f\n" % (p, fr / FPS))
        f.write("file '%s'\n" % seq[-1][0])
    return lst, n
