# -*- coding: utf-8 -*-
# Punti di taglio del prof: ogni pezzo parte e finisce in una pausa (energia minima), su frase intera.
import json, subprocess, numpy as np, sys
sys.path.insert(0, '/home/user/w/b')
import contenuti as c
SRC = '/home/user/w/src/'
SEG = json.load(open(SRC + 'trasc.json'))
SR = 16000
x = np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',SRC+'lez17.mp4','-vn','-ac','1','-ar',str(SR),'-f','s16le','-'],capture_output=True).stdout, np.int16).astype(np.float32)/32768
W = int(.02*SR); n = len(x)//W
E = np.sqrt((x[:n*W].reshape(n, W)**2).mean(1))   # RMS ogni 20 ms
def emin(lo, hi):
    i0, i1 = int(max(lo, 0)/.02), int(hi/.02)+1
    if i1 <= i0: return lo
    return (i0 + int(np.argmin(E[i0:i1])))*.02 + .01
def seg_at(t, key):
    return min(SEG, key=lambda s: abs(s[key]-t))
def word_time(after, tok):
    for s in SEG:
        for t, w in s['parole']:
            if t >= after and w.strip().lower().startswith(tok): return t
def cut(a, b):
    sa, sb = seg_at(a, 'inizio'), seg_at(b, 'fine')
    ia, ib = SEG.index(sa), SEG.index(sb)
    prev_end = SEG[ia-1]['fine'] if ia > 0 else 0; next_start = SEG[ib+1]['inizio'] if ib+1 < len(SEG) else sb['fine']+2
    a0 = sa['inizio'] if abs(sa['inizio']-a) < .5 else a
    b0 = sb['fine'] if abs(sb['fine']-b) < .5 else b
    s = emin(max(prev_end+.03, a0-.6), a0-.12); s = min(s, a0-.1)
    e = emin(b0+.12, min(next_start-.03, b0+.55)); e = max(e, b0+.1)
    return round(s,3), round(e,3), a0, b0, sa, sb
def pezzi_con_pause(a, b):
    """spezza un pezzo dove la pausa interna supera 2,5 s (pausa portata a circa 1 s)"""
    out = []; cur = a
    segs = [s for s in SEG if s['inizio'] >= a-.3 and s['fine'] <= b+.3]
    for p, q in zip(segs, segs[1:]):
        if q['inizio']-p['fine'] > 2.5: out.append((cur, p['fine'])); cur = q['inizio']
    out.append((cur, b)); return out
def piano():
    res = []   # per blocco: lista di tagli [(s,e)]
    for blk in [dict(pezzi=c.INTRO)] + c.BLOCCHI:
        cuts = []
        for (a, b) in blk['pezzi']:
            for (a1, b1) in pezzi_con_pause(a, b):
                cuts.append(cut(a1, b1))
        res.append(cuts)
    return res
if __name__ == '__main__':
    P = piano(); out = []
    for bi, cuts in enumerate(P):
        for (s, e, a0, b0, sa, sb) in cuts:
            fin = sb['testo'].split()[-8:]
            out.append(dict(blocco=bi, taglio_inizio=s, taglio_fine=e, inizio_frase=a0, fine_frase=b0,
                            prime=' '.join(sa['testo'].split()[:6]), ultime=' '.join(fin),
                            finita=sb['testo'].strip()[-1:] in '.?!'))
            print(bi, f"{s:.2f}-{e:.2f}  ({a0:.1f}..{b0:.1f})  «{' '.join(sa['testo'].split()[:5])}» … «{' '.join(fin)}»")
    json.dump(out, open('/home/user/w/b/tagli.json','w'), ensure_ascii=False, indent=1)
    d = sum(e-s for cuts in P for (s,e,*_) in cuts); print('tot prof', round(d,1), 's')
