#!/usr/bin/env python3
"""verifica_innesto.py ORIG.mp4 NUOVO.mp4 TL_ORIG TL_NUOVA : fotogrammi e audio della prof identici prima e dopo l'inserimento, in ogni pezzo D*."""
import sys, json, subprocess, numpy as np
o, n, a, b = sys.argv[1:]; A = {x[0]: x for x in json.load(open(a))}; B = {x[0]: x for x in json.load(open(b))}; ok = True
def fr(v, t): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{t:.6f}', '-i', v, '-frames:v', '5', '-f', 'rawvideo', '-pix_fmt', 'gray', '-'], capture_output=True).stdout, 'u1').astype('i2')
def au(v, t): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{t:.6f}', '-i', v, '-t', '2', '-vn', '-ac', '1', '-ar', '48000', '-f', 'f32le', '-'], capture_output=True).stdout, 'f4')
for k in A:
    assert k in B, k
    if A[k][2] < 5: continue
    for q in (.5, .97):
        t = A[k][1] + 1 + (A[k][2] - 3.5) * q; t = round(t * 30) / 30 + .001; d = round((B[k][1] - A[k][1]) * 30) / 30
        x, y = fr(o, t), fr(n, t + d); dv = np.abs(x - y).max()
        p, r = au(o, t), au(n, t + d); m = min(len(p), len(r)); p, r = p[:m], r[:m]
        c = [float(np.dot(p[960:-960], np.roll(r, s)[960:-960])) for s in range(-240, 241)]; s = int(np.argmax(c)) - 240; e = np.sqrt(np.mean((p - r) ** 2)) / (np.sqrt(np.mean(p ** 2)) + 1e-6)
        z = dv <= 60 and abs(s) <= 48 and e < .1 if np.abs(p).max() > .01 else dv <= 60; ok &= bool(z)
        print(k, round(t, 2), '+%.3f' % d, 'diff video max', dv, 'scarto audio campioni', s, 'errore audio %.3f' % e, 'OK' if z else 'NO')
print('ESITO', 'OK' if ok else 'DA CORREGGERE')
