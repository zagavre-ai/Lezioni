# -*- coding: utf-8 -*-
import sys; sys.path.insert(0, '/home/user/w/prod')
from lib import *
import pezzi as P
CORR = [("Ormani", "Armani"), ("ufficio ostile", "ufficio stile"), ("Ufficio ostile", "Ufficio stile"), ("estrattivi", "astratti"), ("Disquare 2", "DSquared2"), ("El key way", "K-Way"), ("Rencot", "raincoat"),
        ("Pinco e Citroen", "Pinko e Citroën"), ("Bai Gucci", "by Gucci"), ("com-breanding", "co-branding"), ("crosisti", "grossisti"), ("coccorrello", "coccodrillo"), ("commarca commerciale", "marca commerciale"),
        ("diazione", "ideazione"), ("vertilità", "vitalità"), ("continuativi bici", "continuativi basici"), ("maison hermes", "maison Hermès"), ("Playboy", "Playboy"), ("subentro", "inserimento") if False else ("", "")]
def corr(t):
    for a, b in CORR:
        if a: t = t.replace(a, b)
    return t
def ts(s): h, r = divmod(s, 3600); m, r = divmod(r, 60); return '%02d:%02d:%06.3f' % (h, m, r)
def chunks(words, maxc=80):
    out = []; cur = []
    for w in words:
        if cur and len(" ".join(x[1] for x in cur + [w])) > maxc: out.append(cur); cur = []
        cur.append(w)
    if cur: out.append(cur)
    return out
def fmt(txt):
    if len(txt) <= 42: return txt
    w = txt.split(); best = None
    for i in range(1, len(w)):
        a, b = " ".join(w[:i]), " ".join(w[i:])
        if len(a) <= 42 and len(b) <= 42 and (best is None or abs(len(a) - len(b)) < best[0]): best = (abs(len(a) - len(b)), a, b)
    return f"{best[1]}\n{best[2]}" if best else txt
VP = {'COPERTINA': ('BENVENUTO', 1.0), 'GLOSS': ('GLOSSARIO', 1.0), 'RIPFIN': ('RIPASSO_FINALE', 1.0), 'MAPFIN': ('MAPPA_FINALE', 1.0), 'QV': ('VERIFICA_INTRO', 3.2), 'COMPITI': ('COMPITI', 1.0)}
for k in range(1, 9): VP[f'A{k}'] = (f'A{k}_APPROF', 1.0); VP[f'M{k}'] = (f'M{k}_MAPPA', 1.0); VP[f'R{k}'] = (f'P{k}_PILLOLA', 2.6)
def main(tl_path, out):
    tl = json.load(open(tl_path)); cues = []
    for n, t0, d in tl:
        if n.startswith('D'):
            k = int(n[1:]); a, b = [(x[2], x[3]) for x in ARGOMENTI if x[0] == k][0]; iv = prof_cuts(a, b)
            for i in range(a, b + 1):
                w = [(t, corr(p)) for t, p in TR[i]['parole']]
                ch = chunks(w)
                for j, c in enumerate(ch):
                    s = t0 + PREROLL + src2out(iv, c[0][0]); e = (t0 + PREROLL + src2out(iv, ch[j + 1][0][0])) if j + 1 < len(ch) else t0 + PREROLL + src2out(iv, TR[i]['fine'])
                    cues.append((s, max(s + 0.6, e - 0.05), fmt(" ".join(x[1] for x in c))))
        elif n in VP:
            vn, V0 = VP[n]; full = VOCI[vn]
            for s in sentences_(full):
                i = full.find(s); i2 = i + len(s)
                a = t0 + V0 + vtime(vn, i / len(full)); e = t0 + V0 + vtime(vn, min(1.0, i2 / len(full)))
                w = s.split(); 
                for c in chunks([(0, x) for x in w], 80):
                    pass
                parts = chunks([(0, x) for x in w], 80); tot = sum(len(" ".join(y[1] for y in p)) for p in parts); acc = 0
                for p in parts:
                    L = len(" ".join(y[1] for y in p)); s0 = a + (e - a) * acc / tot; s1 = a + (e - a) * (acc + L) / tot; acc += L
                    cues.append((s0, s1 - 0.03, fmt(" ".join(y[1] for y in p))))
    cues.sort()
    with open(out, 'w') as f:
        f.write("WEBVTT\n\n")
        for s, e, t in cues: f.write(f"{ts(s)} --> {ts(e)}\n{t}\n\n")
    print(out, len(cues), 'sottotitoli')
def sentences_(t): return re.split(r'(?<=[.?!]) (?=[A-ZÈ])', t)
if __name__ == '__main__': main(sys.argv[1], sys.argv[2])
