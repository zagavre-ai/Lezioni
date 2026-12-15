# -*- coding: utf-8 -*-
import sys; sys.path.insert(0, '/home/user/w/prod')
import numpy as np
from lib import *
def pcm(f, ss=None, d=None, sr=48000):
    c = ['ffmpeg', '-v', 'error'] + (['-ss', str(ss), '-t', str(d)] if ss is not None else []) + ['-i', f, '-vn', '-ac', '1', '-ar', str(sr), '-f', 's16le', '-']
    return np.frombuffer(subprocess.run(c, capture_output=True).stdout, np.int16).astype(float) / 32768
def timbro(x, sr=48000):
    X = np.abs(np.fft.rfft(x * np.hanning(len(x)))) ** 2; f = np.fft.rfftfreq(len(x), 1 / sr)
    hi = X[f > 4000].sum(); lo = X[f > 100].sum(); return 10 * np.log10(hi / lo)
def tabella_pezzi(tl):
    t = {n: (a, d) for n, a, d in tl}; righe = ["| Argomento | inizio (min:s) | prime parole | fine (min:s) | ultime parole | frase finita |", "|---|---|---|---|---|---|"]
    for k, titolo, a, b in ARGOMENTI:
        iv = prof_cuts(a, b); s0 = t[f'D{k}'][0] + PREROLL; s1 = t[f'D{k}'][0] + t[f'D{k}'][1]
        f = lambda x: f"{int(x//60)}:{x%60:04.1f}"
        tx0 = " ".join(TR[a]['testo'].split()[:7]); tx1 = " ".join(TR[b]['testo'].split()[-8:])
        righe.append(f"| {titolo} | {f(s0)} | {tx0} | {f(s1)} | …{tx1} | {'sì' if TR[b]['testo'].strip()[-1] in '.?!' else 'NO'} |")
    return "\n".join(righe)
if __name__ == '__main__':
    video = sys.argv[1]; tl = json.load(open(W + '/timeline_Parte1.json')); t = {n: (a, d) for n, a, d in tl}
    orig = pcm(SRC, 100, 40); print('timbro originale dB', round(timbro(orig), 1))
    for k, *_ in ARGOMENTI:
        a, d = t[f'D{k}']; x = pcm(video, a + PREROLL + 5, min(40, d - 10)); print('D', k, 'timbro finale dB', round(timbro(x), 1))
    print(tabella_pezzi(tl))
