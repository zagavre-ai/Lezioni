#!/usr/bin/env python3
"""Nelle voci MAPPA_2 e MAPPA_4 manca «Quali sono i» all'inizio, in MAPPA_5 manca tutta la domanda. Le tre domande, con le stesse parole,
sono intere in MAPPA_FIN (stessa voce Kore, della master): si prendono da li'.
MAPPA_FIN ha in coda, dopo l'ultima parola (21,80-21,96 s), uno scoppio di rumore digitale: si toglie, le parole restano intere. uso: prepara_voci.py VOX USCITA"""
import os, shutil, subprocess, sys, wave, numpy as np
V, U = sys.argv[1:]; os.makedirs(U, exist_ok=True); SR = 48000
def rd(n): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f'{V}/{n}.wav', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32).copy()
def liv(x): e = np.abs(x); return np.sqrt((x[e > .02] ** 2).mean())
F = rd('MAPPA_FIN'); k = int(.03 * SR)
# voce: (inizio e fine della domanda in MAPPA_FIN, da dove riparte la voce originale), tutti dentro una pausa
for n, (a, b, r) in {'MAPPA_2': (7.70, 9.98, 3.3), 'MAPPA_4': (14.88, 17.80, 3.0), 'MAPPA_5': (17.92, 21.77, 0.0)}.items():
    x = rd(n); q = F[int(a * SR):int(b * SR)].copy(); q = q[:np.nonzero(np.abs(q) > .01)[0][-1] + int(.1 * SR)]; y = x[int(r * SR):].copy()
    q *= liv(y) / liv(q); q[:k] *= np.linspace(0, 1, k); q[-k:] *= np.linspace(1, 0, k); y[:k] *= np.linspace(0, 1, k)
    z = np.concatenate([q, np.zeros(int(.5 * SR), np.float32), y]); w = wave.open(f'{U}/{n}.wav', 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(z, -.99, .99) * 32767).astype(np.int16).tobytes()); w.close(); print(n, round(len(q) / SR, 2), '+', round(len(y) / SR, 2), 's, livello', round(float(liv(y) / liv(F)), 2))
def scrivi(n, z):
    w = wave.open(f'{U}/{n}.wav', 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(z, -.99, .99) * 32767).astype(np.int16).tobytes()); w.close()
z = F[:int(21.77 * SR)].copy(); z[-k:] *= np.linspace(1, 0, k); scrivi('MAPPA_FIN', z)
for n in ('MAPPA_1', 'MAPPA_3'): shutil.copy(f'{V}/{n}.wav', U)
