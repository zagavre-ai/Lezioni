# -*- coding: utf-8 -*-
# Pezzi della prof: (nome, argomento, segmento_iniziale, segmento_finale) sulla trascrizione.
import json, numpy as np, subprocess, os
W = '/tmp/claude-0/s/509569554591/scratchpad/w'
SEG = json.load(open(f'{W}/tr/prof.json'))
PEZZI = [
 ('INTRO',0, 0, 11),
 ('A1_P1',1, 13, 29),
 ('A2_P1',2, 30, 50), ('A2_P2',2, 51, 63),
 ('A3_P1',3, 64, 84),
 ('A4_P1',4, 85, 135), ('A4_P3',4, 136, 142),
 ('A5_P1',5, 143, 193), ('A5_P2',5, 194, 221), ('A5_P3',5, 222, 255), ('A5_P4',5, 257, 276),
]
def leggi_audio():
    import wave
    w = wave.open(f'{W}/tr/prof.wav'); n = w.getnframes()
    return np.frombuffer(w.readframes(n), dtype=np.int16).astype(np.float32)/32768, w.getframerate()
_A = None
def rms_env(sr=16000, hop=0.01):
    global _A
    if _A is None: _A = leggi_audio()
    a, sr = _A; h = int(sr*hop); n = len(a)//h
    return np.sqrt((a[:n*h].reshape(n, h)**2).mean(1)), hop
def silenzio_migliore(t0, t1, finestra=0.12):
    """istante in [t0,t1] con RMS minimo su una finestra: ritorna (t, rms_db)"""
    e, hop = rms_env(); i0, i1 = int(t0/hop), int(t1/hop); k = int(finestra/hop)
    if i1 - i0 <= k: m = (t0+t1)/2; j = int(m/hop); return m, 20*np.log10(e[j:j+k].mean()+1e-9)
    best = None
    for i in range(i0, i1-k):
        v = e[i:i+k].mean()
        if best is None or v < best[0]: best = (v, i)
    return (best[1]+k/2)*hop, 20*np.log10(best[0]+1e-9)
def parole_pezzo(a, b):
    out = []
    for s in SEG[a:b+1]:
        for t, w in s['parole']: out.append((t, w.strip()))
    return out
def edl(a, b):
    """intervalli (orig_in, orig_out) da tenere con pause compresse; ritorna (inizio, fine, lista_tagli)"""
    segs = SEG[a:b+1]
    t_in = max(0.0, segs[0]['inizio'] - 0.15)
    if a > 0:
        pe = SEG[a-1]['fine']; t_in = max(t_in, pe + 0.02)
    t_out = segs[-1]['fine'] + 0.25
    if b + 1 < len(SEG): t_out = min(t_out, SEG[b+1]['inizio'] - 0.15)
    # taglio d'ingresso/uscita nel silenzio più profondo
    keep = []; cur = t_in
    toks = []  # (t, parola)
    for s in segs:
        for t, w in s['parole']: toks.append((t, w, s))
    # gap fra segmenti consecutivi: candidati alla compressione
    cuts = []
    for i in range(len(segs)-1):
        e0, s1 = segs[i]['fine'], segs[i+1]['inizio']
        gap = s1 - e0
        fine_frase = segs[i]['testo'].rstrip().endswith(('.', '?', '!'))
        lim = 1.2 if fine_frase else 2.5
        if gap > lim:
            # tieni 0.30 s dopo la frase e 0.30 s prima della successiva (totale 0.6 o 1.0)
            tot = 0.6 if fine_frase else 1.0
            cuts.append((e0 + tot/2, s1 - tot/2, gap, fine_frase))
    return t_in, t_out, cuts
