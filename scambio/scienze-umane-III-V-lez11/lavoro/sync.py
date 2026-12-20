# -*- coding: utf-8 -*-
import json, re, unicodedata, difflib
def norm(s):
    s = unicodedata.normalize('NFD', s.lower()); s = ''.join(c for c in s if unicodedata.category(c) != 'Mn')
    return re.sub(r"[^a-z0-9]+", ' ', s).split()
def parole(path='/home/user/w/words.json'):
    T = json.load(open(path)); W = []; cur = None
    for t, w in T:
        if w.startswith(' ') or cur is None or w[:1] in '.,;:?!' and False:
            if cur: W.append(cur)
            cur = [t, w.strip()]
        else: cur[1] += w
    if cur: W.append(cur)
    out = []
    for t, w in W:
        for n in norm(w): out.append((t, n))
    return out
WORDS = parole()
def trova(frase, t0, t1, modo='best'):
    P = norm(frase); k = len(P)
    if not k: return None, 0
    idx = [i for i, (t, w) in enumerate(WORDS) if t0 - 1 <= t <= t1]
    best = (0, None)
    ps = set(P)
    for i in idx:
        seg = [w for t, w in WORDS[i:i + k + 4]]
        # ordine: lunghezza sottosequenza comune
        sm = difflib.SequenceMatcher(None, P, seg, autojunk=False)
        m = sum(b.size for b in sm.get_matching_blocks())
        sc = m / k
        # deve cominciare vicino all'inizio della frase
        if seg[:3] and not (set(seg[:3]) & set(P[:4])): sc *= 0.7
        if sc > best[0] + 1e-9 or (modo == 'first' and sc >= 0.6 and best[0] < 0.6):
            best = (sc, WORDS[i][0])
    return best[1], best[0]
