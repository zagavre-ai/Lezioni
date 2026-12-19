# -*- coding: utf-8 -*-
# Voci Kore vere: trascrizione, confronto parola per parola con il testo, inizio di ogni frase agganciato al silenzio, bordi.
import os, sys, json, re, subprocess, difflib, numpy as np, unicodedata
sys.path.insert(0, '/home/user/w/b')
import contenuti as c
from scene import VOX, sentences, dur_of
def norm(w): return ''.join(ch for ch in unicodedata.normalize('NFD', w.lower()) if unicodedata.category(ch) != 'Mn' and ch.isalnum())
def asr(name):
    f = f'{VOX}/{name}.asr.json'
    if not os.path.exists(f):
        subprocess.run(['python3', '/home/user/Lezioni/kit/tools/trascrivi.py', f'{VOX}/{name}.wav', f'{VOX}/{name}.asr'], check=True, capture_output=True)
    return json.load(open(f))
def words(segs):
    W = []; cur = None
    for sg in segs:
        for t, tok in sg['parole']:
            if tok.startswith(' ') or cur is None:
                if cur: W.append(cur)
                cur = [t, tok.strip()]
            else: cur[1] += tok
    if cur: W.append(cur)
    return W
def numeri_lettere_ok(t): return not re.search(r'\d', t)
def run(name):
    f = f'{VOX}/{name}.wav'
    if not os.path.exists(f): return None
    x = np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-f','s16le','-'], capture_output=True).stdout, np.int16).astype(np.float32) / 32768
    E = np.sqrt(np.convolve(x ** 2, np.ones(320) / 320, 'same'))
    W = words(asr(name)); ss = sentences(c.VOCI[name])
    tw = [(i, norm(w)) for i, s in enumerate(ss) for w in s.split() if norm(w)]
    sm = difflib.SequenceMatcher(None, [w for _, w in tw], [norm(w) for _, w in W], autojunk=False)
    first = {}; match = 0
    for a, b, n in sm.get_matching_blocks():
        for k in range(n):
            si = tw[a + k][0]; match += 1
            first.setdefault(si, W[b + k][0])
    perc = match / max(1, len(tw))
    st = []
    for i in range(len(ss)):
        t = first.get(i)
        if t is None: t = st[-1][0] + 1 if st else 0.0          # frase non agganciata: da riascoltare
        lo, hi = max(0, t - .3), max(0, t - .03); j0, j1 = int(lo * 16000), int(hi * 16000)
        if j1 > j0 and i > 0: t = (j0 + int(np.argmin(E[j0:j1]))) / 16000
        st.append([round(t, 3)])
    d = len(x) / 16000
    al = [[s[0], (st[i + 1][0] if i + 1 < len(st) else d)] for i, s in enumerate(st)]
    json.dump(al, open(f'{VOX}/{name}.align.json', 'w'))
    bordo = float(np.abs(x[-800:]).max()), float(np.abs(x[:800]).max())
    return dict(nome=name, durata=round(d, 2), parole_riconosciute=f'{perc:.0%}', frasi_non_agganciate=[i for i in range(len(ss)) if i not in first],
                bordo_fine_50ms=round(bordo[0], 4), bordo_inizio_50ms=round(bordo[1], 4), mancanti=[w for _, w in tw if w not in {norm(a) for _, a in W}][:15])
if __name__ == '__main__':
    R = [run(n) for n in c.VOCI]; R = [r for r in R if r]
    json.dump(R, open('/home/user/w/out/controllo_voci.json', 'w'), ensure_ascii=False, indent=1)
    for r in R: print(r)
