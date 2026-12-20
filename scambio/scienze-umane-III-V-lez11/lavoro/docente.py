# -*- coding: utf-8 -*-
# Taglia i pezzi del docente: riquadro 4:3 ripulito, audio pulito, pause > 2,5 s accorciate a ~1 s.
import subprocess, json, numpy as np, os, sys
import contenuto as C
SRC = '/home/user/w/mat/lez11.mp4'; WAV = '/home/user/w/src16.wav'
OUT = '/home/user/w/b/doc'; os.makedirs(OUT, exist_ok=True)
X = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', WAV, '-f', 'f32le', '-'], capture_output=True).stdout, np.float32)
SR = 16000
def db(a, b):
    s = X[int(a * SR):int(b * SR)]
    return 20 * np.log10(np.sqrt((s ** 2).mean()) + 1e-9)
def quiet(a, b, w=0.12):
    best = None; t = a
    while t + w <= b:
        e = db(t, t + w)
        if best is None or e < best[0]: best = (e, t)
        t += 0.02
    return best[1] + w / 2, best[0]
def silenzi(a, b, thr=-42, dmin=2.5):
    """intervalli di silenzio >= dmin dentro [a,b]"""
    h = 0.05; res = []; t = a; start = None
    while t < b:
        q = db(t, t + h) < thr
        if q and start is None: start = t
        if not q and start is not None:
            if t - start >= dmin: res.append((start, t))
            start = None
        t += h
    return res
FIN = {}
def prepara(nome):
    a, b = C.PEZZI[nome]
    e2, lv = quiet(b + 0.03, b + 0.62)
    FIN[nome] = e2
    s = a - 0.15
    if nome == 'D2': s = FIN['D1']
    return round(float(s), 3), round(float(e2), 3), float(lv)
if __name__ == '__main__':
    info = {}
    for nome in C.PEZZI:
        s, e, lv = prepara(nome)
        sil = silenzi(s, e)
        # segmenti tenuti: tolgo il centro dei silenzi lasciando 0,5 s a destra e a sinistra
        keep = []; cur = s
        for (x, y) in sil:
            keep.append((cur, x + 0.5)); cur = y - 0.5
        keep.append((cur, e))
        info[nome] = dict(s=s, e=e, livello_fine_db=round(lv, 1), keep=[(float(a), float(b)) for a, b in keep], silenzi=[(float(a), float(b)) for a, b in sil])
        print(nome, s, e, 'fine a %.1f dB' % lv, 'pause lunghe:', [(round(x, 1), round(y - x, 1)) for x, y in sil])
    json.dump(info, open(OUT + '/tagli.json', 'w'), indent=1)
