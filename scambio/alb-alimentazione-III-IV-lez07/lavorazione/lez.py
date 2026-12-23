# Struttura della lezione: pezzi della prof, sottoargomenti, argomenti
import json, re, sys
sys.path.insert(0, '/tmp/w/prod')
MATERIA = "Scienza e cultura dell’alimentazione"
TITOLO = "Grassi e oli"
PIECES = json.load(open('/tmp/w/prod/pieces.json'))   # (a,b) sorgente, agganciati ai fotogrammi

def cl(t):
    """tempo sorgente -> tempo della traccia pulita"""
    acc = 0.0
    for a, b in PIECES:
        if t < a: return acc
        if t <= b: return acc + (t - a)
        acc += b - a
    return acc

TOPICS = [
 (1, "I LIPIDI", "I lipidi: definizione, funzioni e classificazione"),
 (2, "L'OLIO D'OLIVA", "Olio di oliva: tipi, raccolta ed estrazione"),
 (3, "GLI OLI DI SEMI", "Oli di semi e processo di rettificazione"),
 (4, "LA FRITTURA", "Frittura: punto di fumo, acroleina e tipologie"),
 (5, "GRASSI VEGETALI, ANIMALI, MARGARINA E BURRO", "Grassi vegetali, animali, margarina e burro"),
]
# tagli (tempo della frase che segue il taglio): il taglio cade nella pausa, 0,15 s prima della frase
CUT = {'intro_end': 123.8, 'T1': 304.4, 'I2A': 422.9, 'I2B': 999.2, 'T2': 1172.2, 'I3': 1254.8, 'T3': 1631.6, 'T4': 1832.5,
       'I5A': 2071.9, 'I5B': 2150.6}
START, END = 0.9, 2815.0
# pezzi della prof: nome, argomento, da, a
PZ = [
 ('P0', 0, START, 'intro_end'),
 ('P1', 1, 'intro_end', 'T1'),
 ('P2a', 2, 'T1', 'I2A'), ('P2b', 2, 'I2A', 'I2B'), ('P2c', 2, 'I2B', 'T2'),
 ('P3a', 3, 'T2', 'I3'), ('P3b', 3, 'I3', 'T3'),
 ('P4', 4, 'T3', 'T4'),
 ('P5a', 5, 'T4', 'I5A'), ('P5b', 5, 'I5A', 'I5B'), ('P5c', 5, 'I5B', END),
]
# sottoargomenti: (tempo sorgente di inizio, titolo della slide, parole chiave max 5)
SUBT = [
 (0, "Che cosa abbiamo visto finora", ["Linee guida", "Alimenti"]),
 (29.0, "Alimenti che richiedono attenzione", ["Attenzione", "Dose elevata"]),
 (46.4, "Oggi: oli e grassi", ["Condimenti", "Olio d’oliva", "Olio di semi", "Burro", "Margarina"]),
 (81.9, "Un uso corretto, e le prossime lezioni", ["Lipidi", "Uso errato", "Bevande"]),
 (123.8, "Che cosa sono i lipidi", ["Lipidi", "Grassi", "Macronutrienti"]),
 (159.8, "Energia, riserva e vitamine", ["9 kcal al grammo", "Riserva", "Vitamine liposolubili", "AGE"]),
 (233.9, "Come si classificano oli e grassi", ["Stato fisico", "Origine", "Purezza lipidica"]),
 (304.4, "L’oliva è una drupa", ["Drupa", "Epicarpio", "Mesocarpio", "Endocarpio"]),
 (329.9, "L’estrazione dell’olio", ["Frangitura", "Gramolatura", "Separazione", "Fiscoli", "Decanter"]),
 (401.6, "La sansa", ["Sansa", "Residuo solido"]),
 (422.9, "La raccolta delle olive", ["Brucatura", "Abbacchiatura", "Pettinatura", "Meccanica"]),
 (567.5, "Pressatura e centrifugazione", ["Pressatura", "Centrifugazione", "A freddo"]),
 (615.9, "Dopo la pressatura", ["Mosto", "Chiarificazione", "Filtrazione"]),
 (651.8, "La conservazione dell’olio", ["Morchia", "Maturazione", "Contenitori"]),
 (725.4, "Resa e sansifici", ["Resa 15-20%", "Sansa", "Solventi"]),
 (787.1, "Rettificazione e olio lampante", ["Rettificazione", "Olio lampante", "Acidità libera"]),
 (888.0, "La classificazione degli oli di oliva", ["EVO", "Vergine", "Olio di oliva", "Olio di sansa"]),
 (999.2, "L’etichetta: l’origine dell’olio", ["UE (Unione Europea)", "Prodotto in Italia", "Miscele"]),
 (1110.0, "La composizione dell’olio EVO", ["Frazione saponificabile", "Insaponificabile", "Polifenoli"]),
 (1172.2, "Gli oli di semi e la rettificazione", ["Rettificazione", "Deacidificazione", "Decolorazione", "Deodorazione", "Demargarinazione"]),
 (1254.8, "Confronto tra oli di semi", ["Punto di fumo", "Arachide", "Girasole", "Mais"]),
 (1330.7, "Punto di fumo e acroleina", ["Punto di fumo", "Glicerolo", "Acroleina"]),
 (1372.2, "Norme ed etichetta degli oli di semi", ["Acidità 0,5%", "Acido erucico", "Olio di semi vari"]),
 (1471.2, "I principali oli di semi", ["Arachide", "Girasole", "Mais", "Sesamo", "Soia"]),
 (1631.6, "La frittura", ["Frittura a immersione", "Soffritto", "150-180 °C"]),
 (1692.4, "Come friggere bene", ["Olio stabile", "Non riutilizzare", "Punto di fumo"]),
 (1751.7, "L’olio di palma", ["240 °C", "Grassi saturi", "Aterosclerosi"]),
 (1832.5, "Grassi vegetali tropicali", ["Olio di cocco", "Palma e palmisto", "Burro di cacao"]),
 (1920.6, "La margarina e l’idrogenazione", ["Margarina", "Idrogenazione", "Grassi trans"]),
 (2008.0, "La margarina secondo la legge", ["Almeno 80%", "Leggera", "Bassa"]),
 (2071.9, "Il burro e la burrificazione", ["Burro", "Discontinua", "Continua", "Zangolatura"]),
 (2150.6, "Classificazione e tipi di burro", ["Almeno 82%", "Leggero", "Anidro"]),
 (2238.6, "La composizione del burro", ["Energia", "Acidi grassi saturi", "Colesterolo"]),
 (2265.4, "La panna", ["Crema di latte", "Affioramento", "Centrifuga"]),
 (2382.8, "La panna: classificazione", ["Caffetteria 10%", "Cucina 20%", "Montare 30%", "Doppia 48%", "Spray"]),
 (2462.2, "Altri grassi animali", ["Lardo", "Pancetta", "Strutto", "Sugna", "Sego"]),
 (2615.8, "Che cosa ricordare", ["Saturi", "Insaturi", "Vitamine", "Colesterolo"]),
]
def subt(t):
    r = SUBT[0]
    for s in SUBT:
        if s[0] <= t + 1e-6: r = s
    return r

def cards_finali():
    from patch_cards import P
    M = json.load(open('/tmp/w/prod/cards_auto.json'))
    out = []
    for k, m in enumerate(M):
        if k in P:
            p = P[k]
            if p is None: continue
            if isinstance(p, str): out.append((m['t'], p))
            else:
                for t, tx in p: out.append((m['t'] if t is None else t, tx))
        else: out.append((m['t'], m['txt']))
    out.sort(key=lambda x: x[0])
    return out

def bold(s):
    s = s.replace('&', '&amp;').replace('<', '&lt;')
    return re.sub(r'(\d[\d,\.\-–]*\s?(?:%|°C|kcal|mg))', r'<b>\1</b>', s)

def cutpoint(t, pause):
    """taglio nella pausa che precede la frase che comincia a t: 0,15 s prima"""
    best = None
    for a, b in pause:
        if a <= t + 0.05 and b >= t - 1.5 and b <= t + 0.35: best = (a, b)
    if best is None: raise RuntimeError(f'nessuna pausa vicino a {t}')
    a, b = best
    c = max(a + 0.1, b - 0.15)
    return round(c * 30) / 30

def cuts():
    pause = json.load(open('/tmp/w/pause.json'))
    pt = {}
    for k, v in CUT.items(): pt[k] = cutpoint(v, pause)
    pt[START] = START; pt[END] = END
    return pt

def page_order(slides):
    """chiavi delle pagine (schermate bianche numerate) nell'ordine del video"""
    n = {p['name']: len(p['slides']) for p in slides}
    def P(nm): return [f'{nm}:{i}' for i in range(n[nm])]
    o = P('P0')
    o += P('P1') + ['I1', 'M1', 'PIL1']
    o += P('P2a') + ['I2A'] + P('P2b') + ['I2B'] + P('P2c') + ['M2', 'PIL2']
    o += P('P3a') + ['I3'] + P('P3b') + ['M3', 'PIL3']
    o += P('P4') + ['I4', 'M4', 'PIL4']
    o += P('P5a') + ['I5A'] + P('P5b') + ['I5B'] + P('P5c') + ['M5', 'PIL5']
    o += ['GLOSS', 'RIPASSO', 'MAPPAFIN', 'COMPITI']
    return {k: i + 1 for i, k in enumerate(o)}
