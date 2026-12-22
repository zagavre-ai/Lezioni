# Sottotitoli (.vtt) sul video finale: voce del docente (card corrette) + voci Kore (testi delle voci), spenti all'avvio (traccia opzionale)
import sys, json, re
sys.path.insert(0, '/home/user/w/prod')
import prof, contenuti as C
O = '/home/user/w/out'
def ts(t): h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60; return f'{h:02d}:{m:02d}:{s:06.3f}'
def chunks(txt, n=88):
    w = txt.split(); out = []; cur = ''
    for x in w:
        if len((cur + ' ' + x).strip()) > n and cur: out.append(cur); cur = x
        else: cur = (cur + ' ' + x).strip()
    if cur: out.append(cur)
    return out
def lines(c):
    if len(c) <= 42: return c
    w = c.split(); best = None
    for k in range(1, len(w)):
        a, b = ' '.join(w[:k]), ' '.join(w[k:]); sc = max(len(a), len(b))
        if best is None or sc < best[0]: best = (sc, a, b)
    return best[1] + '\n' + best[2]
def kore(p, st):
    import build_pezzi as B, voci as V
    if p in ('SIG', 'SF', 'CPI') or p[0] in 'TQ': return []
    if p == 'V': return []
    i = B.ORD.index(p); h = 2.2 if B.head_trans(i) else 0.3
    if p == 'C': nome, parts, t0 = 'BENVENUTO', B.frasi('BENVENUTO'), h
    elif p == 'A': nome, parts, t0 = 'ARGOMENTI', B.frasi('ARGOMENTI'), h
    elif p[0] == 'I': nome, parts, t0 = 'APPROF' + p[1], B.frasi('APPROF' + p[1]), h
    elif p == 'MF': nome, parts, t0 = 'MAPPA_FIN', B.frasi('MAPPA_FIN'), h
    elif p[0] == 'M': nome, parts, t0 = 'MAPPA' + p[1], [x[4] for x in C.MAPPE[int(p[1]) - 1]['nodi']], h
    elif p == 'RF': nome, parts, t0 = 'RIPASSO_FIN', B.frasi('RIPASSO_FIN'), h
    elif p[0] == 'R': nome, parts, t0 = 'RIPASSO' + p[1], C.PILLOLE[int(p[1]) - 1], h + 0.2 + 3.32 + 0.3
    elif p == 'G': nome, parts, t0 = 'GLOSSARIO', B.frasi('GLOSSARIO'), h
    elif p == 'CP': nome, parts, t0 = 'COMPITI', B.frasi('COMPITI'), h
    else: return []
    tm, d = V.parti(nome, parts); out = []
    # frasi spezzate dai due punti: unisco in cue da una frase intera
    cur = None
    for (a, b), tx in zip(tm, parts):
        ch = chunks(tx); tot = sum(len(c) for c in ch); x = a
        for c in ch:
            y = x + (b - a) * len(c) / tot; out.append((st + t0 + x, st + t0 + y - 0.03, lines(c))); x = y
    return out
def genera(tl, out):
    cues = []
    for p, st, d in tl:
        if p[0] == 'D':
            pl = prof.piano_pezzo(p); cs = pl['cards']
            for k, (t, tx, _) in enumerate(cs):
                tx = tx.replace('**', ''); nxt = cs[k + 1][0] if k + 1 < len(cs) else pl['dur'] - 0.3
                e = min(nxt - 0.08, t + len(tx.split()) / 2.4 + 0.4)
                ch = chunks(tx); tot = sum(len(c) for c in ch); a = t
                for c in ch:
                    b = a + (e - t) * len(c) / tot; cues.append((st + a, st + b - 0.03, lines(c))); a = b
        else:
            cues += kore(p, st)
    cues.sort()
    open(out, 'w').write('WEBVTT\n\n' + '\n'.join(f'{ts(a)} --> {ts(b)}\n{t}\n' for a, b, t in cues))
    print('vtt', out, len(cues), 'cue')
if __name__ == '__main__':
    a = json.load(open(f'{O}/assembla.json')); genera(a['ctimeline'], sys.argv[1])
