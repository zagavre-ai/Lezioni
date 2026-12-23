# Le cinque mappe del docente, ridisegnate (stessa struttura, stesse parole), colori BES
# colori: 0 pesca (centrale) · 1 celeste (date e sequenze) · 2 paglierino (parole chiave) · 3 menta (esempi e opere) · 4 lilla (conseguenze)
def ul(*items): return '<ul>' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>'
def sb(t): return f'<div class="sb">{t}</div>'

MAPS = {}
# ---------- mappa 1
MAPS[1] = {'title': 'Lipidi: definizione, funzioni e classificazione', 'nodes': [
 {'id': 'ce', 'k': 'ce', 'c': 0, 'x': 460, 'y': 130, 'w': 1000, 'h': 150, 'html': 'Lipidi: definizione, funzioni e classificazione', 'cue': 'Mappa lipidi'},
 {'id': 'a', 'p': 'ce', 'k': 'he', 'c': 2, 'x': 60, 'y': 350, 'w': 520, 'h': 96, 'html': 'Definizione ed energia', 'cue': 'Definizione ed energia'},
 {'id': 'ab', 'p': 'a', 'c': 3, 'x': 60, 'y': 490, 'w': 520, 'html': ul('Macronutrienti con densità energetica più alta → 9 kcal/g (chilocalorie al grammo)', 'Riserva energetica dell’organismo'), 'cue': 'macronutrienti con la densità'},
 {'id': 'b', 'p': 'ce', 'k': 'he', 'c': 2, 'x': 650, 'y': 350, 'w': 520, 'h': 96, 'html': 'Funzioni principali', 'cue': 'Funzioni principali'},
 {'id': 'bb', 'p': 'b', 'c': 3, 'x': 650, 'y': 490, 'w': 520, 'html': ul('Assorbimento vitamine liposolubili (A, D, E, K)', 'Apporto di acidi grassi essenziali (AGE) → es. acido linoleico', 'Struttura delle membrane cellulari'), 'cue': 'assorbimento delle vitamine'},
 {'id': 'c', 'p': 'ce', 'k': 'he', 'c': 2, 'x': 1240, 'y': 350, 'w': 620, 'h': 96, 'html': 'Criteri di classificazione', 'cue': 'Criteri di classificazione'},
 {'id': 'cb', 'p': 'c', 'c': 3, 'x': 1240, 'y': 490, 'w': 620, 'html': sb('Stato fisico a 20°C') + ul('Oli → liquidi', 'Grassi → solidi / semisolidi') + sb('Origine') + ul('Vegetale → olive, semi, frutti esotici', 'Animale → burro, lardo, strutto') + sb('Purezza lipidica') + ul('Oli → 100% lipidi', 'Burro → ~82%', 'Margarina → ~80%'), 'cue': 'Stato fisico a venti'},
], 'fine': 'Ecco la mappa completa'}
# ---------- mappa 2
MAPS[2] = {'title': 'Olio di oliva: tipi, raccolta ed estrazione', 'nodes': [
 {'id': 'ce', 'k': 'ce', 'c': 0, 'x': 80, 'y': 380, 'w': 880, 'h': 150, 'html': 'Olio di oliva: tipi, raccolta ed estrazione', 'cue': 'Mappa olio di oliva'},
 {'id': 's', 'p': 'ce', 'route': 'side', 'ey': 330, 'k': 'he', 'c': 2, 'x': 1040, 'y': 108, 'w': 560, 'h': 84, 'html': 'Estrazione meccanica', 'cue': 'Estrazione meccanica'},
 {'id': 'sb', 'p': 's', 'route': 'right', 'c': 1, 'x': 1130, 'y': 215, 'w': 730, 'html': ul('Frangitura → rottura pareti cellulari', 'Gramolatura → coalescenza gocce d’olio', 'Separazione', 'pressione (fiscoli)', 'centrifugazione (decanter)', 'Chiarificazione e filtrazione'), 'cue': 'frangitura cioè rottura'},
 {'id': 'a', 'p': 'ce', 'k': 'he', 'c': 2, 'x': 60, 'y': 640, 'w': 700, 'h': 84, 'html': 'Classificazione commerciale', 'cue': 'Classificazione commerciale'},
 {'id': 'ab', 'p': 'a', 'c': 3, 'x': 60, 'y': 770, 'w': 700, 'html': ul('Extravergine (EVO) → acidità ≤ 0,8%, senza difetti', 'Vergine → acidità ≤ 2%', 'Lampante → acidità &gt; 2%, non commestibile (da rettificare)', 'Olio di oliva composto → raffinato + vergine', 'Olio di sansa → da residuo solido tramite solventi'), 'cue': 'extravergine in sigla'},
 {'id': 'b', 'p': 'ce', 'k': 'he', 'c': 2, 'x': 800, 'y': 640, 'w': 480, 'h': 84, 'html': 'Struttura dell’oliva (drupa)', 'cue': "Struttura dell'oliva"},
 {'id': 'bb', 'p': 'b', 'c': 3, 'x': 800, 'y': 770, 'w': 480, 'html': ul('Epicarpio → buccia', 'Mesocarpio → polpa ricca d’olio', 'Endocarpio → nocciolo'), 'cue': 'epicarpio la buccia'},
 {'id': 'c', 'p': 'ce', 'k': 'he', 'c': 2, 'x': 1320, 'y': 640, 'w': 540, 'h': 84, 'html': 'Metodi di raccolta', 'cue': 'Metodi di raccolta'},
 {'id': 'cb', 'p': 'c', 'c': 3, 'x': 1320, 'y': 770, 'w': 540, 'html': ul('Brucatura (a mano, alta qualità)', 'Abbacchiatura (pertiche)', 'Pettinatura', 'Meccanica (scuotitori)'), 'cue': 'brucatura a mano'},
], 'fine': 'Ecco la mappa completa'}
# ---------- mappa 3
MAPS[3] = {'title': 'Oli di semi e processo di rettificazione', 'nodes': [
 {'id': 'ce', 'k': 'ce', 'c': 0, 'x': 460, 'y': 130, 'w': 1000, 'h': 150, 'html': 'Oli di semi e processo di rettificazione', 'cue': 'Mappa oli di semi'},
 {'id': 'a', 'p': 'ce', 'k': 'he', 'c': 2, 'x': 120, 'y': 390, 'w': 760, 'h': 100, 'html': 'Rettificazione (raffinazione)', 'cue': 'Rettificazione detta anche'},
 {'id': 'ab', 'p': 'a', 'c': 1, 'x': 120, 'y': 560, 'w': 760, 'html': 'Necessaria per rendere commestibili:' + ul('molti oli di semi', 'olio lampante') + 'Fasi:' + ul('deacidificazione', 'decolorazione', 'deodorazione', 'demargarinazione'), 'cue': 'Le fasi sono'},
 {'id': 'b', 'p': 'ce', 'k': 'he', 'c': 2, 'x': 1000, 'y': 390, 'w': 800, 'h': 100, 'html': 'Principali oli di semi', 'cue': 'Principali oli di semi'},
 {'id': 'bb', 'p': 'b', 'c': 3, 'x': 1000, 'y': 560, 'w': 800, 'html': ul('Arachide → ideale per frittura, alto punto di fumo (180°C)', 'Girasole → ricco di acido linoleico (50%) e vitamina E', 'Mais → fitosteroli ipocolesterolemizzanti', 'Soia → il più consumato al mondo, ricco di polinsaturi'), 'cue': 'Arachide ideale per la frittura'},
], 'fine': 'Ecco la mappa completa'}
# ---------- mappa 4
MAPS[4] = {'title': 'Frittura: punto di fumo, acroleina e tipologie', 'nodes': [
 {'id': 'ce', 'k': 'ce', 'c': 0, 'x': 80, 'y': 400, 'w': 880, 'h': 150, 'html': 'Frittura: punto di fumo, acroleina e tipologie', 'cue': 'Mappa frittura'},
 {'id': 's', 'p': 'ce', 'route': 'side', 'ey': 340, 'k': 'he', 'c': 2, 'x': 1040, 'y': 108, 'w': 620, 'h': 84, 'html': 'Tipologie di frittura', 'cue': 'Tipologie di frittura'},
 {'id': 'sb', 'p': 's', 'route': 'right', 'c': 3, 'x': 1130, 'y': 215, 'w': 730, 'html': ul('Frittura a immersione (deep frying)', 'Soffritto'), 'cue': 'frittura a immersione'},
 {'id': 'a', 'p': 'ce', 'k': 'he', 'c': 2, 'x': 60, 'y': 660, 'w': 560, 'h': 84, 'html': 'Buona frittura', 'cue': 'Buona frittura'},
 {'id': 'ab', 'p': 'a', 'c': 3, 'x': 60, 'y': 790, 'w': 560, 'html': ul('Usare oli stabili → arachide o oliva', 'Non riutilizzare l’olio', 'Evitare contatto prolungato con l’aria'), 'cue': 'usare oli stabili'},
 {'id': 'b', 'p': 'ce', 'k': 'he', 'c': 2, 'x': 680, 'y': 660, 'w': 560, 'h': 84, 'html': 'Punto di fumo', 'cue': 'Punto di fumo temperatura'},
 {'id': 'bb', 'p': 'b', 'c': 3, 'x': 680, 'y': 790, 'w': 560, 'html': ul('Temperatura di decomposizione dell’olio → dipende da:', 'acidità', 'composizione'), 'cue': 'temperatura di decomposizione'},
 {'id': 'c', 'p': 'ce', 'k': 'he', 'c': 2, 'x': 1300, 'y': 660, 'w': 560, 'h': 84, 'html': 'Acroleina', 'cue': 'Acroleina sostanza'},
 {'id': 'cb', 'p': 'c', 'c': 4, 'x': 1300, 'y': 790, 'w': 560, 'html': 'Sostanza tossica prodotta dalla disidratazione del glicerolo quando si supera il punto di fumo', 'cue': 'sostanza tossica prodotta'},
], 'fine': 'Ecco la mappa completa'}
# ---------- mappa 5
MAPS[5] = {'title': 'Grassi vegetali, animali, margarina e burro', 'nodes': [
 {'id': 'ce', 'k': 'ce', 'c': 0, 'x': 80, 'y': 430, 'w': 880, 'h': 150, 'html': 'Grassi vegetali, animali, margarina e burro', 'cue': 'Mappa grassi vegetali'},
 {'id': 's', 'p': 'ce', 'route': 'side', 'ey': 372, 'k': 'he', 'c': 2, 'x': 1040, 'y': 108, 'w': 400, 'h': 84, 'html': 'Burro', 'cue': 'Burro ottenuto'},
 {'id': 'sb', 'p': 's', 'route': 'right', 'c': 3, 'x': 1130, 'y': 215, 'w': 730, 'html': ul('Ottenuto da panna o crema di latte', 'Produzione → pastorizzazione, maturazione, zangolatura', 'Tipi → centrifugato, leggero, anidro', 'Nutrizione → ricco di saturi, vitamine liposolubili, colesterolo (~250 mg/100 g)'), 'cue': 'ottenuto da panna'},
 {'id': 'a', 'p': 'ce', 'k': 'he', 'c': 2, 'x': 60, 'y': 650, 'w': 600, 'h': 84, 'html': 'Grassi vegetali', 'cue': 'Grassi vegetali olio di cocco'},
 {'id': 'ab', 'p': 'a', 'c': 3, 'x': 60, 'y': 770, 'w': 600, 'html': ul('Olio di cocco → 90% acidi grassi saturi', 'Olio di palma/palmisto → resistenti al calore, ricchi di saturi', 'Burro di cacao → solido sotto 20°C, contiene saturi + acido oleico'), 'cue': 'olio di cocco novanta'},
 {'id': 'b', 'p': 'ce', 'k': 'he', 'c': 2, 'x': 700, 'y': 650, 'w': 560, 'h': 84, 'html': 'Margarina e idrogenazione', 'cue': 'Margarina e idrogenazione'},
 {'id': 'bb', 'p': 'b', 'c': 4, 'x': 700, 'y': 770, 'w': 560, 'html': ul('Processo: oli liquidi → solidi tramite idrogeno molecolare', 'Rischio: formazione grassi trans → nocivi per cuore e membrane cellulari'), 'cue': 'Processo da oli liquidi'},
 {'id': 'c', 'p': 'ce', 'k': 'he', 'c': 2, 'x': 1300, 'y': 650, 'w': 560, 'h': 84, 'html': 'Grassi animali', 'cue': 'Grassi animali lardo'},
 {'id': 'cb', 'p': 'c', 'c': 3, 'x': 1300, 'y': 770, 'w': 560, 'html': ul('Lardo → tessuto adiposo sottocutaneo', 'Pancetta → tessuto adiposo ventrale', 'Strutto → fusione tessuti adiposi interni', 'Sego → bovini/ovini, uso industriale'), 'cue': 'lardo tessuto adiposo sottocutaneo'},
], 'fine': 'Ecco la mappa completa'}

# ---- geometria definitiva (x, y, w, h) per mappa
GEO = {
 2: {'ce': (80, 300, 880, 130), 's': (1000, 90, 560, 84), 'sb': (1000, 185, 860, None),
     'a': (30, 570, 880, 84), 'ab': (30, 690, 880, None), 'b': (940, 570, 420, 100), 'bb': (940, 690, 420, None), 'c': (1390, 570, 480, 84), 'cb': (1390, 690, 480, None)},
 4: {'ce': (80, 330, 880, 150), 's': (1000, 100, 560, 84), 'sb': (1000, 205, 860, None),
     'a': (60, 580, 560, 84), 'ab': (60, 700, 560, None), 'b': (680, 580, 560, 84), 'bb': (680, 700, 560, None), 'c': (1300, 580, 560, 84), 'cb': (1300, 700, 560, None)},
 5: {'ce': (80, 340, 880, 140), 's': (1000, 100, 400, 84), 'sb': (1000, 205, 860, None),
     'a': (30, 570, 640, 84), 'ab': (30, 685, 640, None), 'b': (700, 570, 520, 84), 'bb': (700, 685, 520, None), 'c': (1240, 570, 640, 84), 'cb': (1240, 685, 640, None)},
}
for k, g in GEO.items():
    for n in MAPS[k]['nodes']:
        x, y, w, h = g[n['id']]; n['x'], n['y'], n['w'] = x, y, w
        if h: n['h'] = h
        else: n.pop('h', None)
        if n.get('route') in ('side', 'right'): n['route'] = 'side' if n['id'] == 's' else 'down'

for n in MAPS[2]['nodes']:
    if n['id'] in ('a','b','c'): n['ym'] = 520
