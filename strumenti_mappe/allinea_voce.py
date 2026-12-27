#!/usr/bin/env python3
"""Allinea le frasi dei riquadri alla trascrizione di una voce e confronta le parole.
Uso: python3 allinea_voce.py mappa.json trascrizione.json [uscita.json]
  mappa.json: box con "ordine" e "voce" (frase letta); trascrizione.json: uscita di kit/tools/trascrivi.py
Scrive: {"inizi_box":[...], "confronto": {"parole_testo":n, "parole_voce":m, "somiglianza":0..1, "differenze":[...]}}
Un inizio per passo (ordine). I tempi sono quelli della prima parola della frase del riquadro."""
import json, re, sys, difflib, unicodedata

def norm(s):
    s = unicodedata.normalize('NFD', s.lower()); s = ''.join(c for c in s if unicodedata.category(c) != 'Mn')
    return re.sub(r'[^a-z0-9]+', ' ', s).strip()

def main():
    d = json.load(open(sys.argv[1])); tr = json.load(open(sys.argv[2]))
    box = sorted(d['box'], key=lambda b: b.get('ordine', 0))
    passi = {}
    for b in box: passi.setdefault(b.get('ordine', 0), []).append(b)
    frasi = [' '.join(b['voce'] for b in passi[k] if b.get('voce')) for k in sorted(passi)]
    # voce attesa: testo di tutte le frasi, con indice di inizio di ognuna
    atteso, pos = '', []
    for f in frasi:
        pos.append(len(atteso)); atteso += norm(f) + ' '
    # voce reale: testo con il tempo di ogni carattere
    reale, tempi = '', []
    for s in tr:
        for t, p in s['parole']:
            n = norm(p) if p.strip() else ''
            if p.startswith(' ') and reale and not reale.endswith(' '): reale += ' '; tempi.append(t)
            for ch in n: reale += ch; tempi.append(t)
    sm = difflib.SequenceMatcher(None, atteso, reale, autojunk=False)
    mappa = {}
    for a, b, n in sm.get_matching_blocks():
        for k in range(n): mappa[a + k] = b + k
    inizi = []
    for p in pos:
        q = p
        while q < len(atteso) and q not in mappa: q += 1
        inizi.append(round(tempi[mappa[q]] if q in mappa else (inizi[-1] if inizi else 0.0), 2))
    inizi[0] = 0.0
    wav = sys.argv[4] if len(sys.argv) > 4 else None
    if wav:
        import subprocess
        D = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', wav], capture_output=True, text=True).stdout)
        r = subprocess.run(['ffmpeg', '-i', wav, '-af', 'silencedetect=n=-35dB:d=0.2', '-f', 'null', '-'], capture_output=True, text=True).stderr
        ini = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', r)]; fin = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', r)]
        pause = [(a + b) / 2 for a, b in zip(ini, fin)]
        # ancore buone = tempi crescenti di almeno 1 s; le altre si interpolano sulle parole
        parole = [max(1, len(f.split())) for f in frasi]; tot = sum(parole)
        buoni = [0]
        for i in range(1, len(inizi)):
            if inizi[i] - inizi[buoni[-1]] >= 1.0 and inizi[i] < D - 1.0: buoni.append(i)
        for a_, b_ in zip(buoni, buoni[1:] + [len(inizi)]):
            t0 = inizi[a_]; t1 = inizi[b_] if b_ < len(inizi) else D
            w = sum(parole[a_:b_]); c = 0
            for i in range(a_, b_):
                if i > a_: inizi[i] = round(t0 + (t1 - t0) * c / w, 2)
                c += parole[i]
        for i in range(1, len(inizi)):
            if pause:
                p = min(pause, key=lambda x: abs(x - inizi[i]))
                if abs(p - inizi[i]) < 0.8 and p > inizi[i - 1] + 0.5: inizi[i] = round(p, 2)
    # differenze a livello di parola (le cifre della trascrizione contro le lettere del testo sono attese)
    wa, wr = atteso.split(), reale.split()
    s2 = difflib.SequenceMatcher(None, wa, wr, autojunk=False); diff = []
    for op, i1, i2, j1, j2 in s2.get_opcodes():
        if op != 'equal': diff.append({'testo': ' '.join(wa[i1:i2]), 'voce': ' '.join(wr[j1:j2])})
    out = {'inizi_box': inizi, 'confronto': {'parole_testo': len(wa), 'parole_voce': len(wr), 'somiglianza': round(s2.ratio(), 3), 'differenze': diff}}
    if len(sys.argv) > 3: json.dump(out, open(sys.argv[3], 'w'), ensure_ascii=False, indent=1)
    print(json.dumps(out, ensure_ascii=False))

if __name__ == '__main__':
    main()
