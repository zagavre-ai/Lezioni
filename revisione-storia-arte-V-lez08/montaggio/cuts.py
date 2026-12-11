import json, bisect
T = json.load(open('/tmp/w/trasc.json'))
# pezzi: nome -> (seg_inizio, seg_fine, slide di partenza)
PEZZI = {'D0': (0, 20), 'D1': (21, 169), 'D2': (170, 285), 'D3': (286, 401), 'D4': (406, 472), 'D5': (473, 571), 'D6': (572, 632)}
HEAD, TAIL = 0.15, 0.25
def piece(nome):
    a, b = PEZZI[nome]
    segs = T[a:b + 1]
    prev_fine = T[a - 1]['fine'] if a > 0 else 0.0
    nxt_ini = T[b + 1]['inizio'] if b + 1 < len(T) else T[b]['fine'] + 5
    start = max(segs[0]['inizio'] - HEAD, (prev_fine + segs[0]['inizio']) / 2 if prev_fine > segs[0]['inizio'] - HEAD else prev_fine)
    end = min(segs[-1]['fine'] + TAIL, (segs[-1]['fine'] + nxt_ini) / 2 + 0.05 if nxt_ini - segs[-1]['fine'] < 2 * TAIL else segs[-1]['fine'] + TAIL)
    iv = []; cur = start
    for i in range(1, len(segs)):
        gap = segs[i]['inizio'] - segs[i - 1]['fine']
        if gap > 2.5:
            iv.append((cur, segs[i - 1]['fine'] + 0.5)); cur = segs[i]['inizio'] - 0.5
    iv.append((cur, end))
    return dict(nome=nome, start=start, end=end, iv=iv, segs=segs)

def orig2out(iv, t):
    """tempo originale -> tempo nel pezzo montato (solo dentro gli intervalli tenuti)"""
    acc = 0.0
    for a, b in iv:
        if t < a: return acc
        if t <= b: return acc + (t - a)
        acc += b - a
    return acc
def durata(iv): return sum(b - a for a, b in iv)
if __name__ == '__main__':
    for n in PEZZI:
        p = piece(n)
        last = p['segs'][-1]; words = ''.join(w for _, w in last['parole'])[-80:]
        print(n, round(p['start'], 2), round(p['end'], 2), 'dur', round(durata(p['iv']), 1), 'tagli', len(p['iv']) - 1, '|', words)
