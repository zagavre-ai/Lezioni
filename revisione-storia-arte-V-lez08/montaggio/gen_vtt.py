import sys, json, re
sys.path.insert(0, '/tmp/w')
from cuts import piece, orig2out
import pieces_k as K
from eng import dur, TESTI, voce_tempi, B, voce
CORR = [(r'\b(Munck|Monk)\b', 'Munch'), (r'di Moon\b', 'di Munch'), (r'\bEdvunk\b', 'Edvard Munch'), (r'\b(Kirkner|Kirken|Kirchener)\b', 'Kirchner'), (r'\bErnest Ludwig', 'Ernst Ludwig'), (r'\bGimmel\b', 'Simmel'), (r'di Renese\b', 'di Dresda'), (r'\bVergmund\b', 'Sigmund'), (r'\b(Climit|Clint|Climate)\b', 'Klimt'), (r'\b(Adressa|Adresa|Dresa|Desta)\b', 'Dresda'), (r'\bDiebruck\b', 'Die Brücke'), (r'\b(Brucche|Debruc)\b', 'Brücke'), (r'\bNauman\b', 'Naumann'), (r'\bMu Tesius\b', 'Muthesius'), (r'\bMathesius\b', 'Muthesius'), (r'\bHerman\b', 'Hermann'), (r'\b(Mattis|Matis)\b', 'Matisse'), (r'\bGogin\b', 'Gauguin'), (r'\bPolsignac\b', 'Paul Signac'), (r'\bMobiliani\b', 'Modigliani'), (r'\bPlaspigal\b', 'Place Pigalle'), (r'\bMulle Rouge\b', 'Moulin Rouge'), (r'\b(Kandinski|Kandinsk|Candinski|Kaninsky)\b', 'Kandinskij'), (r'\bImprovvisione\b', 'Improvvisazione'), (r'\b(Cocoska|Cokoska)\b', 'Kokoschka'), (r'\b(Egon Chile|Econ Cile)\b', 'Egon Schiele'), (r'\b(goncile|Goncile|Scile)\b', 'Schiele'), (r'\bMachler\b', 'Mahler'), (r'\bAbraccio\b', 'abbraccio'), (r'\bLurlo\b', "L'urlo"), (r'\bPazio\b', 'Spazio'), (r'Arnoux', 'Art Nouveau'), (r'\bAr [Nn]ouveau', 'Art Nouveau'), (r'barone Osman', 'barone Haussmann'), (r'Venese', 'viennese'), (r'\bNice\b', 'Nietzsche'), (r'il nostro Book', 'il nostro Munch'), (r'Obleu', 'Blaue'), (r'Diebrik ed der Blau\b', 'Die Brücke e Der Blaue Reiter'), (r'Post Dummer Plus', 'Potsdamer Platz'), (r'Post Dummer', 'Potsdamer Platz'), (r'astratismo', 'astrattismo'), (r'\bUh me\b', ''), (r'Kandinsky', 'Kandinskij'), (r'Bruk\b', 'Brücke'), (r'Brucke', 'Brücke'), (r'\bRider\b', 'Reiter'), (r'\bMark\b', 'Marc'), (r'\bMarck\b', 'Marc'), (r'\bBlau\b', 'Blaue'),
        (r'\bClee\b', 'Klee'), (r'\bKokoshka\b', 'Kokoschka'), (r'\bOscar\b', 'Oskar'), (r'\bMunk\b', 'Munch'), (r'\bVasili\b', 'Vasilij'), (r'\bGeorge\b', 'Georg'),
        (r'Analiszeremo', 'Analizzeremo'), (r'\bDeutsche Werkbund\b', 'Deutscher Werkbund'), (r"L'espressionismo", "L'Espressionismo"), (r'\bespressionismo\b', 'Espressionismo')]
def fix(t):
    for a, b in CORR: t = re.sub(a, b, t)
    return t
def ts(x):
    h = int(x // 3600); m = int(x % 3600 // 60); s = x % 60
    return f'{h:02d}:{m:02d}:{s:06.3f}'
def blocchi(testo, a, b):
    """spezza il testo in blocchi da max 2 righe x 42 caratteri nel tempo [a,b]"""
    parole = testo.split(); righe = []; cur = ''
    for w in parole:
        if len(cur) + len(w) + 1 > 42 and cur: righe.append(cur); cur = w
        else: cur = (cur + ' ' + w).strip()
    if cur: righe.append(cur)
    bl = [righe[i:i + 2] for i in range(0, len(righe), 2)]
    tot = sum(len(' '.join(x)) for x in bl); out = []; t = a
    for x in bl:
        d = (b - a) * len(' '.join(x)) / max(1, tot)
        out.append((t, t + d, '\n'.join(x))); t += d
    return out
OFF = {'COVER': [('A0_COPERTINA', 0.7)], 'COMP': [('COMPITI', 0.6)], 'RF': [('R_RIPASSO_FINALE', 0.5)]}
def voices_of(n):
    if n in OFF: return OFF[n]
    if n[0] == 'S' and n[1:].isdigit(): return [(f'A{n[1:]}_APPROF', 0.5)]
    if n[0] == 'P' and n[1:].isdigit(): return [(f'A{n[1:]}_PILLOLA', 1.6)]
    if n == 'SP':
        d1 = dur(voce('S_SPIEGONE_1')); return [('S_SPIEGONE_1', 0.5), ('S_SPIEGONE_2', 0.5 + d1 + 0.8)]
    if n == 'GL':
        d1 = dur(voce('G_GLOSSARIO_1')); return [('G_GLOSSARIO_1', 0.5), ('G_GLOSSARIO_2', 0.5 + d1 + 0.9)]
    if n == 'MAP':
        out = []; off = 0.5
        for b in ['M_MAPPA_1', 'M_MAPPA_2', 'M_MAPPA_3', 'M_MAPPA_4']:
            vn = K.vname(b); out.append((b, off)); off += dur(voce(vn)) + 0.35
        return out
    return []
def main(tlf, out):
    tl = json.load(open(tlf)); cues = []
    for n, t0, d in tl:
        if n[0] == 'D' and n[1:].isdigit():
            p = piece(n); iv = p['iv']
            for s in p['segs']:
                a, b = s['inizio'], s['fine']
                if not any(x <= a + 0.01 and b <= y + 0.01 for x, y in iv): continue
                txt = fix(s['testo']).strip()
                if len(txt) < 2 or txt.lower().strip('. ') in ('mm-hmm', 'mm', 'uh', 'um', 'eh', 'yeah'): continue
                for (x, y, tt) in blocchi(txt, t0 + orig2out(iv, a), t0 + orig2out(iv, b)): cues.append((x, y, tt))
        else:
            for (vn0, off) in voices_of(n):
                vn = K.vname(vn0); testo = TESTI[vn]; ss = K.sents(testo); pos = 0; tt = []
                for i, s in enumerate(ss):
                    j = testo.find(s, pos); pos = j
                    tt.append(voce_tempi(vn, s[:40], j))
                vend = dur(voce(vn))
                for i, s in enumerate(ss):
                    a = tt[i]; b = tt[i + 1] if i + 1 < len(ss) else vend
                    for (x, y, z) in blocchi(K.cifre(s), t0 + off + a, t0 + off + b - 0.05): cues.append((x, y, z))
    cues.sort()
    # niente sovrapposizioni
    res = []
    for i, (a, b, t) in enumerate(cues):
        if i + 1 < len(cues): b = min(b, cues[i + 1][0] - 0.01)
        if b - a >= 0.4: res.append((a, b, t))
    with open(out, 'w') as f:
        f.write('WEBVTT\n\n')
        for i, (a, b, t) in enumerate(res): f.write(f'{i+1}\n{ts(a)} --> {ts(b)}\n{t}\n\n')
    print(out, len(res))
if __name__ == '__main__': main(sys.argv[1], sys.argv[2])
