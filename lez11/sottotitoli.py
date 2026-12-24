# -*- coding: utf-8 -*-
# Sottotitoli .vtt dal json di trascrizione del video FINALE, con i termini corretti del materiale del docente.
import json, re, sys
src, out = sys.argv[1], sys.argv[2]
FIX = [(r'\blipovitaminosi\b','ipovitaminosi'),(r'\bsagli\b','sali'),(r'\bgoccio\b','gozzo'),(r'\bcaria\b','carie'),(r'\bvidina\b','avidina'),(r'\bla avidina\b','l’avidina'),
 (r'\bisozima\b','lisozima'),(r'\blisocima\b','lisozima'),(r'\bglucosi inolati\b','glucosinolati'),(r'\bpolifoenoli\b','polifenoli'),(r'\bcurcomina\b','curcumina'),
 (r'\bantoanidina\b','antocianidine'),(r'\bspagliato\b','spaiato'),(r'\bippotalamo\b','ipotalamo'),(r'\bseta\b','sete'),(r'\bDH\b','ADH'),(r'\bberi beri\b','beri-beri'),
 (r'\brhodopsina\b','rodopsina'),(r'\bfito composti\b','fitocomposti'),(r'\bfattori vitamino simili\b','fattori vitaminosimili'),(r'\bdisadratazione\b','disidratazione'),
 (r'\bCASL\b','Castle'),(r'\bnel potalamo\b','nell’ipotalamo'),(r'\bacido salico\b','acido ossalico'),(r'\boligo elementi\b','oligoelementi'),(r'\bmicro organismi\b','microrganismi')]
FILL = re.compile(r'(?i)\b(um+|uh+|ehm+|eh+)\b[,.]?\s*')
def fix(t):
    t = FILL.sub('', t)
    for a, b in FIX: t = re.sub(a, b, t)
    return re.sub(r'\s+', ' ', t).strip()
def ts(x): h = int(x // 3600); m = int(x % 3600 // 60); s = x % 60; return f'{h:02d}:{m:02d}:{s:06.3f}'
seg = json.load(open(src)); seg = seg if isinstance(seg, list) else seg['segmenti']
righe = ['WEBVTT', '']
for s in seg:
    t = fix(s['testo'])
    if not t: continue
    # spezza frasi lunghe in blocchi di max ~84 caratteri, con tempi proporzionali
    parole = t.split(); blocchi = []; cur = []
    for w in parole:
        cur.append(w)
        if len(' '.join(cur)) > 80 and (w[-1] in ',;:.?!' or len(' '.join(cur)) > 100): blocchi.append(cur); cur = []
    if cur: blocchi.append(cur)
    tot = sum(len(' '.join(b)) for b in blocchi); a = s['inizio']; d = s['fine'] - s['inizio']
    for b in blocchi:
        txt = ' '.join(b); fine = a + d * len(txt) / tot
        mid = len(b) // 2 if len(txt) > 42 else 0
        txt = ' '.join(b[:mid]) + '\n' + ' '.join(b[mid:]) if mid else txt
        righe += [f'{ts(a)} --> {ts(fine)}', txt, '']; a = fine
open(out, 'w', encoding='utf-8').write('\n'.join(righe)); print('ok', len(righe) // 4, 'sottotitoli')
