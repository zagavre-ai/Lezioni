# -*- coding: utf-8 -*-
# Sottotitoli .vtt: voce del prof (trascrizione corretta con i termini del materiale) e voci narranti, sui tempi del video FINALE.
import sys, json, re
sys.path.insert(0, '/home/user/w/b')
import contenuti as c, taglio_prof, scene
SEG = taglio_prof.SEG
FIX = [(r'\bd\s?CA\b', 'DCA'), (r'\b[Dd]ca\b', 'DCA'), (r'\b[Gg]ap\b', 'GAP'), (r'\b(YAD|Yad|YA D|Ayad|IA|had|Iad|Lad)\b', 'IAD'), (r'\bIA\.', 'IAD.'),
       (r'\bPro Ana\b', 'pro-ana'), (r'\bPro Mia\b', 'pro-mia'), (r'centro di urno', 'centro diurno'), (r'\banoresia\b', 'anoressia'), (r'\bAnoresia\b', 'Anoressia'),
       (r'\bSERDI?\b|\bSRD\b', 'SerD'), (r'\bcovid diannove\b', 'Covid-19'), (r'in kodan', 'in coda'), (r'\bdiciannove\b', 'diciannove'),
       (r'\bdi\s*CA\b', 'DCA'), (r'una nomala', "un'anomala"), (r'visione distorto', 'visione distorta'), (r'impulsi irresistibili', 'impulsi irresistibili'),
       (r'\bAvrà\b', 'Avrà'), (r'Disturbo d\'alimentazione controllata', "Disturbo da alimentazione incontrollata"), (r'\bYAD\b', 'IAD'), (r'\bcento strutture\b', '108 strutture'),
       (r'\bIAD\.\b', 'IAD.'), (r'\bd\' CA\b', 'DCA'), (r'tre milioni', '3 milioni'), (r'quattro livelli', 'quattro livelli')]
SKIP = {(846.3, 848.2)}   # tratto incomprensibile in trascrizione (da confermare ascoltando)
def corr(t):
    for a, b in FIX: t = re.sub(a, b, t)
    return re.sub(r'\s+', ' ', t).strip()
def chunks(words, maxc=42):
    """words [(t,parola)] -> blocchi di max 2 righe x 42 caratteri, 1-6 s, su pause e punteggiatura"""
    out = []; cur = []; 
    def flush():
        nonlocal cur
        if cur: out.append(cur); cur = []
    for i, (t, w) in enumerate(words):
        cur.append((t, w)); txt = ' '.join(x for _, x in cur)
        gap = (words[i + 1][0] - t) if i + 1 < len(words) else 9
        if len(txt) >= 70 or (cur[-1][1][-1:] in '.?!' and len(txt) > 25) or (len(txt) > 40 and (cur[-1][1][-1:] in ',;:' or gap > .5)) or (cur[-1][0] - cur[0][0] > 5.5): flush()
    flush(); return out
def righe(txt, maxc=42):
    if len(txt) <= maxc: return txt
    w = txt.split(); best = None
    for i in range(1, len(w)):
        a, b = ' '.join(w[:i]), ' '.join(w[i:]); m = max(len(a), len(b))
        if best is None or m < best[0]: best = (m, a + '\n' + b)
    return best[1]
def ts(s): h, r = divmod(s, 3600); m, r = divmod(r, 60); return '%02d:%02d:%06.3f' % (h, m, r)
def vtt(timeline, out, voices=None):
    st = {n: t for n, t, l in timeline}; P = taglio_prof.piano(); cues = []
    q = lambda d: round(d * 30) / 30
    for bi, cuts in enumerate(P):
        base = st['COV_P'] if bi == 0 else st[f'P{bi}']; o = 0.0
        for (s, e, *_ ) in cuts:
            L = q(e - s)
            words = []
            for sg in SEG:
                if sg['fine'] < s or sg['inizio'] > s + L or (round(sg['inizio'], 1), round(sg['fine'], 1)) in SKIP: continue
                # parole del segmento con la parola iniziale unita ai pezzi (token che iniziano con spazio = nuova parola)
                cur = None
                for t, tok in sg['parole']:
                    if tok.startswith(' ') or cur is None:
                        if cur: words.append(cur)
                        cur = [t, tok.strip()]
                    else: cur[1] += tok
                if cur: words.append(cur)
            words = [(t, w) for t, w in words if s <= t < s + L and w]
            # correzioni a livello di frase: ricostruisco il testo e riallineo per parole
            txt = corr(' '.join(w for _, w in words)); tw = txt.split()
            if len(tw) != len(words):                       # le correzioni hanno cambiato il numero di parole: distribuisco i tempi
                import numpy as np
                tt = [t for t, _ in words]; idx = np.linspace(0, len(tt) - 1, len(tw)); words = [(tt[int(round(i))], w) for i, w in zip(idx, tw)]
            else: words = [(t, w2) for (t, _), w2 in zip(words, tw)]
            for ch in chunks(words):
                a = base + o + (ch[0][0] - s); nxt = None
                b = base + o + (ch[-1][0] - s) + .6
                cues.append((a, b, righe(' '.join(w for _, w in ch))))
            o += L
    # voci narranti
    for n, nm in [(k, k) for k in c.VOCI if k != 'PILL']:
        pass
    cues.sort()
    res = []
    for i, (a, b, t) in enumerate(cues):
        if i + 1 < len(cues): b = min(b, cues[i + 1][0] - .02)
        if b - a < .4: b = a + .5
        res.append(f"{ts(a)} --> {ts(b)}\n{t}\n")
    open(out, 'w').write('WEBVTT\n\n' + '\n'.join(res)); return len(res)
if __name__ == '__main__':
    tl = json.load(open(sys.argv[1])); print(vtt(tl, sys.argv[2]), 'cue')
