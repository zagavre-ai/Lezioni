#!/usr/bin/env python3
"""Labbra e voce della prof prima e dopo l'inserimento. uso: controllo_sincrono.py ORIG.mp4 timeline_vecchia NUOVO.mp4 timeline_nuova
Per ogni pezzo P*: spostamento dell'audio e del video rispetto all'atteso, e la loro differenza (limite 0,04 s)."""
import json, subprocess, sys, numpy as np
O, TO, V, TV = sys.argv[1:]; SR = 48000; N = {x[0]: x[1] for x in json.load(open(TV))}; T = [x for x in json.load(open(TO)) if x[0][0] == 'P']
def au(f, t, d):  # si parte 6 s prima e si scarta: la posizione e' esatta anche alle giunte
    a = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{t:.4f}', '-t', str(d), '-i', f, '-vn', '-ac', '1', '-ar', str(SR), '-f', 's16le', '-'], capture_output=True).stdout; return np.frombuffer(a, np.int16).astype(float)
def fr(f, t, n):
    a = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{t:.4f}', '-i', f, '-frames:v', str(n), '-an', '-vf', 'showinfo,crop=140:140:1600:135,format=gray', '-f', 'rawvideo', '-'], capture_output=True).stdout; return np.frombuffer(a, np.uint8).reshape(-1, 19600).astype(float)
peg = 0
for p, t0, l in T:
    q = l / 2; a = au(V, N[p] + q - .1, 3.2); b = au(O, t0 + q, 3); n = len(a) + len(b)
    c = np.fft.irfft(np.fft.rfft(a, n) * np.conj(np.fft.rfft(b, n)), n); da = int(np.argmax(c[:len(a) - len(b) + 1])) / SR - .1
    A = fr(V, N[p] + q - 6 / 30, 24); B = fr(O, t0 + q, 12); i = int(np.argmin([np.abs(A[i:i + 12] - B).mean() for i in range(13)])); dv = (i - 6) / 30
    s = da - dv; peg = max(peg, abs(s)); print(f'{p}: audio {da:+.3f} video {dv:+.3f} scarto {s:+.3f}')
print('scarto massimo', round(peg, 3), '(il video si misura a passi di 1 fotogramma = 0,033 s)')
