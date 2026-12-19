# -*- coding: utf-8 -*-
# Dopo la codifica: timeline, quiz, verifica, compiti, sottotitoli .vtt (sul video finale), scheda, dispensa e PDF mappe.
import os, sys, json, re, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dati, voci, monta as m
OUT = '/home/user/w/out'; EV = json.load(open(f'{OUT}/eventi.json'))['ev']; DUR = json.load(open(f'{OUT}/eventi.json'))['durata']
Q = lambda n: f'{n}'
def timeline():
    tl = []; pz = {p.nome: p for p in m.costruisci()[0]}
    def d(n): return round(pz[n].dur, 2)
    for n in (1, 2, 3, 4):
        tl.append([f'T{n}', round(EV[f'T{n}_titolo'], 3), d(f'T{n}_titolo')])
        tl.append([f'Q{n}', round(EV[f'Q{n}_quiz'], 3), d(f'Q{n}_quiz')])
    tl += [['GLOSSARIO', round(EV['GLOSSARIO'], 3), d('GLOSSARIO')], ['RIEPILOGO', round(EV['RIEPILOGO'], 3), d('RIEPILOGO')],
           ['VERIFICA', round(EV['VERIFICA'], 3), d('VERIFICA')], ['COMPITI', round(EV['COMPITI_INTRO'], 3), 0]]
    tl.sort(key=lambda x: x[1]); return tl

def jsons():
    qz = {}
    for n in (1, 2, 3, 4):
        items = []
        for p, ris in dati.QUIZ[n]:
            items.append(dict(p=p, a=ris[0], w=ris[1:4], ref=ris[0]))
        qz[f'Q{n}'] = dict(title=f"Quiz {n} · {dati.ARGOMENTI[n - 1]['titolo']}", items=items)
    json.dump(qz, open(f'{OUT}/quiz_argomenti_Parte1.json', 'w'), ensure_ascii=False, indent=1)
    import openpyxl
    w = openpyxl.load_workbook('/home/user/w/mat/DOMANDE LEZIONE 5.xlsx').active; it = []
    for r in list(w.iter_rows(values_only=True))[1:]:
        if r[0]: it.append(dict(p=r[0].strip(), a=str(r[1]).strip(), w=[str(x).strip() for x in r[2:5]], ref=str(r[1]).strip()))
    json.dump(dict(title='Verifica finale · ' + dati.TITOLO, soglia=80, t_verifica=round(EV['VERIFICA'], 3), items=it), open(f'{OUT}/verifica_finale_Parte1.json', 'w'), ensure_ascii=False, indent=1)
    json.dump(dict(titolo='Compiti · ' + dati.TITOLO, t_compiti=round(EV['COMPITI_INTRO'], 3), esercizi=[dict(testo=c) for c in dati.COMPITI]), open(f'{OUT}/compiti.json', 'w'), ensure_ascii=False, indent=1)
    json.dump(timeline(), open(f'{OUT}/timeline_Parte1.json', 'w'), indent=1)

CORR = [(r'\bLewis (Thurston\w*|Thurman\w*|Terman\w*)', 'Lewis Terman'), (r'\bThurstone?\b|\bThurston\b|\bThurman\b', 'Thurstone'), (r'Weshler|Wessler|Wechsler|Vächer|Wexler', 'Wechsler'), (r'Goldeman|Goldman', 'Goleman'),
        (r'Störberg|Stoberg|Sternberg', 'Sternberg'), (r'Joy Paul Give for|Joy Paul Guilford', 'J. P. Guilford'), (r'Weltheimer|Wertheimer', 'Wertheimer'), (r'Hennis|Ennis', 'Ennis'),
        (r'\bintenzione\b', 'intensione'), (r'\bintención\b', 'intensione'), (r'\bE intensione', 'e intensione'), (r'deuttiv', 'deduttiv'), (r'deutt', 'deduttiv'), (r'Köhler|Kohler', 'Köhler'),
        (r'Binet', 'Binet'), (r'\bSTIM\b', 'STEM'), (r'\bQI\b', 'Q.I.'), (r'pre-percettivo', 'percettivo'), (r'intuzione', 'intuizione'), (r'\bgestalt\b', 'Gestalt'),
        (r'Insight o intuizione', 'insight, cioè intuizione'), (r'viso-percettivo', 'visuo-percettivo'), (r'Gardner|Gardener', 'Gardner')]
FILL = {'um', 'uh', 'mm', 'eh', 'ehm', 'u', 'but', 'okay', 'higher'}
def pulisci(t):
    for a, b in CORR: t = re.sub(a, b, t)
    return re.sub(r'\s+', ' ', t).strip()

def ts(t):
    h, r = divmod(t, 3600); mi, s = divmod(r, 60); return '%02d:%02d:%06.3f' % (h, mi, s)
def vtt():
    cues = []
    segs = json.load(open('/home/user/w/trasc.json'))
    prof = [p for p in m.costruisci()[0] if p.prof]
    for p in prof:
        a, b = p.prof; t0 = EV[p.nome]
        for s in segs:
            if s['fine'] < a or s['inizio'] > b: continue
            # parole con tempi
            par = []
            for t, tok in s['parole']:
                if tok.startswith(' ') or not par: par.append([t, tok.strip()])
                else: par[-1][1] += tok
            par = [(t, w) for t, w in par if t >= a and t <= b and w.lower().strip('.,;?!') not in FILL]
            cur = [];
            def flush():
                if not cur: return
                txt = pulisci(' '.join(w for _, w in cur)); txt = re.sub(r'\s+([.,;:?!])', r'\1', txt)
                if len(txt) > 1: cues.append([t0 + cur[0][0] - a, t0 + min(cur[-1][0] + 0.5, b) - a, txt])
            for t, w in par:
                if cur and (len(' '.join(x for _, x in cur)) + len(w) > 78 or (t - cur[-1][0] > 1.2)): flush(); cur = []
                cur.append((t, w))
            flush(); cur = []
    off = dict(COP1=0.4, ARGOMENTI=0.3, GLOSSARIO=0.9, RIEPILOGO=0.9, COMPITI=0.3, MAPPA1=0.0, MAPPA2=0.0, MAPPA3=0.0, MAPPA4=0.0, MAPPA_FIN=0.0,
               RIP1=3.2, RIP2=3.2, RIP3=3.2, RIP4=3.2, A1=0.15, A2=0.15, A3=0.15, A4=0.15)
    nomev = dict(COP1='BENVENUTO', ARGOMENTI='ARGOMENTI', GLOSSARIO='GLOSSARIO', RIEPILOGO='RIEPILOGO', COMPITI='COMPITI', MAPPA1='M1', MAPPA2='M2', MAPPA3='M3', MAPPA4='M4', MAPPA_FIN='M5',
                 RIP1='R1', RIP2='R2', RIP3='R3', RIP4='R4', A1='A1', A2='A2', A3='A3', A4='A4')
    for pn, vn in nomev.items():
        v = voci.info(vn); st = v['starts'] + [v['dur']]; base = EV[pn] + off[pn]
        for k, fr in enumerate(dati.V[vn]):
            cues.append([base + st[k], base + st[k + 1] - 0.05, pulisci(fr)])
    def spezza(c):
        a, b, tx = c
        if len(tx) <= 68: return [c]
        mid = len(tx) // 2; best = None
        for i, ch in enumerate(tx):
            if ch in ',;:.' and abs(i - mid) < (abs(best - mid) if best is not None else 10 ** 9): best = i
        if best is None or abs(best - mid) > 25: best = tx.rfind(' ', 0, mid) if tx.rfind(' ', 0, mid) > 0 else mid
        p1, p2 = tx[:best + 1].strip(), tx[best + 1:].strip(); tm = a + (b - a) * len(p1) / len(tx)
        return spezza([a, tm, p1]) + spezza([tm, b, p2])
    cues = [x for c in cues for x in spezza(c)]
    cues.sort(key=lambda c: c[0])
    out = ['WEBVTT', '']
    for i, (a, b, tx) in enumerate(cues):
        if i + 1 < len(cues) and b > cues[i + 1][0]: b = cues[i + 1][0] - 0.02
        if b - a < 0.4: b = a + 0.4
        # max 2 righe da 42
        ws = tx.split(' '); righe = []; cur = ''
        for w in ws:
            if len(cur) + len(w) + 1 > 42 and cur: righe.append(cur); cur = w
            else: cur = (cur + ' ' + w).strip()
        righe.append(cur)
        out += [str(i + 1), f'{ts(a)} --> {ts(b)}', '\n'.join(righe), '']
    open(f'{OUT}/Psicologia_Lez5_Parte1_1080p.vtt', 'w').write('\n'.join(out))
    return len(cues)

if __name__ == '__main__':
    jsons(); print('cues', vtt())
