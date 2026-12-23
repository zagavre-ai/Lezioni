import sys, os, json, subprocess
sys.path.insert(0, '/tmp/w/prod')
from lib import *
import kore as K, prof_build as PB, contenuto_prof as CP
XF = 0.35
PROF = {p['id']: p for p in CP.PEZZI}
# ordine della lezione: (id, tipo, argomenti)
ORDER = ['S0', 'C0', 'D0', 'AR',
 'T1', 'D1', 'A1', 'M1', 'R1', 'Q1', 'T2', 'D2', 'A2', 'M2', 'R2', 'Q2', 'T3', 'D3', 'A3', 'M3', 'R3', 'Q3',
 'T4', 'D4a', 'A4', 'D4b', 'R4', 'Q4', 'T5', 'D5a', 'A5', 'D5b', 'SAP', 'D5c', 'M4', 'R5', 'Q5', 'T6', 'D6', 'A6', 'R6', 'Q6',
 'GL', 'RF', 'MF', 'VE', 'FP', 'CI', 'CO']
OWN = lambda i: i[0] in 'TRQ' and i not in ('RF',) or i in ('VE', 'CI')   # schede con jingle proprio (T*, R1-6, Q*, VE, CI)
def kind(i): return 'sig' if i in ('S0', 'FP') else ('prof' if i in PROF else 'kore')
def npages(i): return len(PROF[i]['slides']) if i in PROF else (0 if i in ('S0', 'FP') else 1)
PAGE = {}; pg = 1
for i in ORDER: PAGE[i] = pg; pg += npages(i)
def make(i, force=False):
    idx = ORDER.index(i); prev = ORDER[idx - 1] if idx else None; nxt = ORDER[idx + 1] if idx + 1 < len(ORDER) else None
    pg = PAGE[i]; k = kind(i)
    if k == 'prof': return PB.build_piece(PROF[i], pg)
    if k == 'sig':
        out = SEG + i + '.mkv'
        src = P + 'sigla_materia.mp4' if i == 'S0' else '/home/user/Lezioni/kit/sigle/Sigla_finale_5s_con_avviso_diritti.mp4'
        if not os.path.exists(out):
            r = sh(['ffmpeg', '-v', 'error', '-y', '-i', src, '-vf', 'scale=1920:1080,fps=30,format=yuv420p', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '15', '-c:a', 'pcm_s16le', '-ar', '48000', '-ac', '2', out])
            if r.returncode: raise RuntimeError(r.stderr[-400:])
        return dict(id=i, file=out, durata=dur_file(out))
    pk = kind(prev) if prev else None; nk = kind(nxt) if nxt else None
    own = OWN(i)
    K.CTX.clear()
    if not own and prev and prev != 'CI':
        K.CTX['jh'] = True
    if nk == 'prof' and not own: K.CTX['jt'] = True
    lead = 2.0 if K.CTX.get('jh') else 1.2; tail = 2.2 if K.CTX.get('jt') else 1.2
    n = int(i[1]) if i[0] in 'TRQAM' and i[1:].isdigit() else None
    if i == 'C0': return K.cover(pg, lead=2.0, tail=tail)
    if i == 'AR': return K.argomenti(pg, lead=lead, tail=tail)
    if i[0] == 'T' and i[1:].isdigit(): return K.titolo(n, pg)
    if i[0] == 'Q' and i[1:].isdigit(): return K.quiz(n, pg)
    if i[0] == 'R' and i[1:].isdigit(): return K.pillola(n, pg, tail=tail)
    if i[0] == 'A' and i[1:].isdigit(): return K.approf('T' + i[1], pg, lead=lead, tail=tail)
    if i == 'SAP': return K.sapevi(pg, lead=lead, tail=tail)
    if i[0] == 'M' and i[1:].isdigit() and i != 'MF': return K.mappa(n, pg, lead=lead, tail=tail)
    if i == 'MF': return K.mappa_finale(pg, lead=lead, tail=tail)
    if i == 'GL': return K.glossario(pg, lead=lead, tail=tail)
    if i == 'RF': return K.ripasso_finale(pg, lead=lead, tail=tail)
    if i == 'VE': return K.verifica(pg, int(open(P + 'n_verifica.txt').read()))
    if i == 'CI': return K.compiti_intro(pg)
    if i == 'CO': return K.compiti(pg, lead=lead, tail=1.5)
    raise ValueError(i)
def OWN_NEXT_SKIP(i, prev):  # niente jingle di passaggio se la scheda ha gia' il suo
    return False
if __name__ == '__main__':
    for i in sys.argv[1:]:
        print(make(i))
