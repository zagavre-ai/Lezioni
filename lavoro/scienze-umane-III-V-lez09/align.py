import sys, os, json, re, subprocess
sys.path.insert(0, '/home/user/work/b')
from eng import *

def _norm(s):
    return re.sub(r'[^a-zàèéìòù0-9]', '', s.lower())

def asr(name):
    """parole trascritte della voce reale: [(t, token)] ; None se è un segnaposto"""
    f = f'{VOX}/{name}.wav'
    if not os.path.exists(f):
        return None
    j = f'{VOX}/{name}.asr.json'
    if not os.path.exists(j):
        subprocess.run(['python3', K + '/tools/trascrivi.py', f, f'{VOX}/{name}.asr'], check=True, capture_output=True)
        os.replace(f'{VOX}/{name}.asr.json', j) if os.path.exists(f'{VOX}/{name}.asr.json') else None
    S = json.load(open(j))
    return [(p[0], p[1]) for s in S for p in s['parole']]

def vdur(name, text):
    f, real = voice(name, text)
    return dur(f), real

def char_times(name, text, marks):
    """marks: lista di posizioni (indice di carattere in text) -> tempi (s) relativi all'inizio della voce"""
    f, real = voice(name, text)
    D = dur(f)
    W_ = asr(name) if real else None
    L = len(text)
    if not W_:
        return [D * m / max(1, L) for m in marks], D, real
    # sequenza di lettere ASR con tempo del token
    letters = []; times = []
    for t, tok in W_:
        for ch in _norm(tok):
            letters.append(ch); times.append(t)
    # lettere del testo con indice originale
    tl = [(i, ch) for i, ch in enumerate(text.lower()) if re.match(r'[a-zàèéìòù0-9]', ch)]
    n = len(tl); m = len(letters)
    out = []
    for mk in marks:
        k = sum(1 for i, _ in tl if i < mk)       # lettere prima del segno
        j = min(m - 1, int(round(k * m / max(1, n))))
        # aggancio al token con pausa più lunga prima (±8 token)
        best = j; bg = -1
        for q in range(max(0, j - 14), min(m, j + 14)):
            if q == 0 or times[q] != times[q - 1]:
                gap = times[q] - (times[q - 1] if q else -1)
                if gap > bg and abs(q - j) <= 14:
                    bg = gap; best = q
        out.append(max(0.0, times[best] - 0.05))
    return out, D, real

def sentences(text):
    parts = re.split(r'(?<=[.:?!])\s+', text.strip())
    res = []; pos = 0
    for p in parts:
        i = text.index(p, pos); res.append((p, i)); pos = i + len(p)
    return res
