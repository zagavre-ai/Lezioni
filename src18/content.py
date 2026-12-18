# Contenuti · Psicologia I-II · lezione «Introduzione alle scienze umane» · testi dalle slide del prof (LEZIONE.1.4.pdf) e dal suo parlato
import json, re
TITOLO = "Introduzione alle scienze umane"
ARGOMENTI = [  # (titolo scheda, etichetta slide)
    ("Le scienze umane come strumento", "Lo strumento"),
    ("I temi vicini ai giovani", "Temi vicini ai giovani"),
    ("Scienze umane e scienze della natura", "Umane e natura"),
    ("I fattori che influenzano il comportamento", "I fattori del comportamento"),
    ("Le discipline e il percorso di studio", "Discipline e percorso"),
]
SEG = json.load(open('/tmp/w/tr/lez1.json'))
def seg_at(t):
    return min(SEG, key=lambda s: abs(s['inizio'] - t))
def cut(a, b):
    sa = seg_at(a); sb = seg_at(b)
    i = SEG.index(sb); nxt = SEG[i + 1]['inizio'] if i + 1 < len(SEG) else sb['fine'] + 1
    c0 = sa['parole'][0][0] - 0.15
    c1 = min(sb['fine'] + 0.22, (sb['fine'] + nxt) / 2 + 0.05)
    return round(max(0, c0), 2), round(c1, 2)
def wt(t0, rx):
    s = seg_at(t0)
    for t, w in s['parole']:
        if re.search(rx, w, re.I): return round(t, 2)
    return s['inizio']
def sc(title, cards, kw, t0=None): return {'title': title, 'cards': cards, 'kw': kw, 't0': t0}

PEZZI_PROF = {}
def P(name, a, b, label, scenes):
    c0, c1 = cut(a, b)
    PEZZI_PROF[name] = {'c0': c0, 'c1': c1, 'label': label, 'scene': [('cards', s, (s['t0'] if s['t0'] is not None else c0)) for s in scenes]}

P('T1', 158.2, 324.9, 'Lo strumento', [sc('Le scienze umane come strumento', [
    ('Le Scienze umane come strumento', 'non solo una materia teorica, ma una chiave per comprendere le proprie esperienze vissute.', 158.2),
    ('Decodificare', 'interpretare, saper leggere correttamente ciò che abbiamo vissuto, ciò che ci viene raccontato, da altri o da noi.', 176.1),
    ('Obiettivo', "aprire e analizzare i diversi contesti dell'esistenza umana.", 318.2)],
    ['Scienze umane', 'Strumento', 'Esperienze vissute', 'Decodificare', 'Esistenza umana'])])

P('T2a', 327.0, 504.6, 'Temi vicini ai giovani', [sc('Temi vicini ai giovani', [
    ('Temi vicini ai giovani', "analisi delle relazioni quotidiane, della ricerca di sé e dell'inserimento in una società multiculturale e tecnologica.", 327.0),
    (None, "La psicologia ci fa capire che la crescita, la transizione, la costruzione di noi dipende da una serie di fattori, sia genetici che ambientali, quindi interni ed esterni.", wt(355.7, r'psicolog')),
    (None, "È molto importante capire che è un percorso frastagliato, anche denso di contrasti.", wt(399.7, r'import'))],
    ['Relazioni quotidiane', 'Ricerca di sé', 'Società multiculturale', 'Fattori interni ed esterni'])])

P('T2b', 522.3, 668.0, 'Temi vicini ai giovani', [sc('La società di oggi', [
    (None, "Queste discipline offrono una chiave di lettura per interpretare la transizione verso l'età adulta e la ricerca di se stessi.", 528.7),
    (None, "I giovani d'oggi si trovano a navigare in una società intrinsecamente multiculturale e ipertecnologica.", 551.9),
    (None, "È una scienza del presente: si studia in base al contesto in cui si vive, il contesto storico.", wt(573.2, r'scienza'))],
    ['Società multiculturale', 'Ipertecnologica', 'Scienza del presente', 'Contesto storico'])])

P('T2c', 671.1, 776.2, 'Temi vicini ai giovani', [sc('Dialogare con gli altri', [
    (None, "Ma anche l'intergenerazionalità, quindi la complessità di dialogare per un adolescente, magari con i familiari, con i nonni, con gli zii.", 675.4),
    (None, "Avere a che fare con gli altri non è semplice. Questa è la lezione più importante.", wt(691.2, r'avere')),
    (None, "Sono discipline scientificamente indagabili: c'è un metodo scientifico, che poi è sempre lo stesso.", 711.2)],
    ['Intergenerazionalità', 'Dialogo', 'Metodo scientifico'])])

P('T3a', 783.3, 844.0, 'Umane e natura', [sc('Oggetto di studio differente', [
    ('Scienze della natura', 'studiano la realtà materiale: la biologia, la fisica e la chimica.', 783.3),
    (None, 'Cercano leggi fisiche universali, costanti e ripetibili.', 827.6),
    ('Scienze umane', "studiano l'essere umano, le sue azioni e la sua mente.", 844.0)],
    ['Realtà materiale', 'Leggi universali', 'Essere umano', 'Mente'])])

P('T3b', 851.4, 1174.5, 'Umane e natura', [
    sc("L'essere umano come soggetto", [
        (None, "Le scienze umane studiano l'essere umano, in quanto soggetto relazionale.", 851.4),
        (None, 'I comportamenti umani sono guidati da fattori interni ed esterni infinitamente più sfaccettati.', 884.4),
        (None, 'Non esiste una sola prospettiva, ma tante sfaccettature di questo prisma, tanti lati per costruire la soggettività.', 1022.3)],
        ['Soggetto relazionale', 'Fattori interni ed esterni', 'Una sola prospettiva?']),
    sc('Obiettivo comune e ricerca delle cause', [
        (None, 'Un singolo comportamento spesso può essere analizzato da tanti punti di vista.', 1034.5),
        ('Obiettivo comune', 'spiegare e comprendere la realtà circostante attraverso il metodo scientifico.', 1154.6),
        ('Ricerca delle cause', 'identificare le «leggi» o i fattori che determinano i comportamenti delle persone.', 1164.9)],
        ['Metodo scientifico', 'Cause', 'Comportamenti'], t0=1034.0)])

P('T4a', 1177.1, 1417.9, 'I fattori del comportamento', [sc('Natura multi-causale', [
    ('Natura multi-causale', 'le azioni umane non dipendono mai da una sola causa.', 1219.8),
    (None, 'La dimensione storica è infatti essenziale per le scienze umane.', 1234.9),
    (None, "Un esempio concreto di questa complessità è rintracciabile nell'analisi di un insuccesso scolastico.", 1273.1)],
    ['Multi-causale', 'Dimensione storica', 'Insuccesso scolastico'])])

P('T4b', 1421.9, 1573.3, 'I fattori del comportamento', [sc('I fattori che influenzano il comportamento', [
    ('Fattori biologici e di sviluppo', 'la crescita e le tappe evolutive della persona.', 1430.8),
    ("Influenza dell'ambiente", 'il contesto sociale, le relazioni interpersonali e il ruolo della famiglia e della scuola.', 1473.6),
    ('Dimensione storica', 'come i comportamenti, i valori e le tradizioni cambiano nel corso del tempo.', 1489.8)],
    ['Fattori biologici', 'Ambiente', 'Famiglia e scuola', 'Dimensione storica'])])

P('T5a', 1579.5, 1658.3, 'Discipline e percorso', [
    sc('Le principali discipline delle Scienze umane', [
        ('Psicologia', "studia il comportamento e i processi mentali dell'individuo.", 1582.6),
        ('Sociologia', 'analizza le strutture sociali, le istituzioni e i processi di interazione nei gruppi.', 1612.9),
        ('Antropologia', 'studia i popoli e le diverse culture umane nel mondo.', 1637.3)],
        ['Psicologia', 'Sociologia', 'Antropologia']),
    sc('Le principali discipline delle Scienze umane', [
        ('Metodologia della ricerca', 'offre gli strumenti scientifici e le tecniche per svolgere le indagini sul campo.', 1645.4)],
        ['Metodologia', 'Indagini sul campo'], t0=1645.0)])

P('T5b', 1661.8, 1819.6, 'Discipline e percorso', [
    sc('Il percorso di studio nel primo biennio', [
        (None, 'La psicologia si occupa dello studio scientifico del comportamento e dei processi mentali.', 1689.3),
        (None, "La sociologia sposta il focus sull'aspetto collettivo, studiando le strutture.", 1702.8),
        (None, "L'antropologia si dedica invece allo studio dei popoli e delle culture, in chiave comparativa.", 1720.7)],
        ['Psicologia', 'Sociologia', 'Antropologia']),
    sc('Il percorso di studio nel primo biennio', [
        (None, 'Infine, la metodologia della ricerca fornisce lo statuto scientifico a questo intero impianto.', 1737.6),
        ('Articolazione del programma', 'studio approfondito della psicologia (processi cognitivi, memoria, pensiero).', 1763.5),
        ('Educazione civica', 'integrazione con percorsi per riflettere sui temi di attualità della società civile.', wt(1768.2, r'educazione'))],
        ['Programma', 'Psicologia', 'Educazione civica'], t0=1737.0)])

APPROF = {
 'A1': {'voce': 'AN1', 'titolo': 'Strumento e chiave', 'punti': [1, 2, 4, 5]},
 'A2': {'voce': 'AN3', 'titolo': 'Relazioni quotidiane e ricerca di sé', 'punti': [1, 3, 4, 5]},
 'A3': {'voce': 'AN4', 'titolo': 'Una società multiculturale e tecnologica', 'punti': [1, 2, 3, 4]},
 'A4': {'voce': 'AN5', 'titolo': 'Oggetto di studio differente', 'punti': [1, 2, 3, 4]},
 'A5': {'voce': 'AN6', 'titolo': 'La ricerca delle cause', 'punti': [1, 2, 3, 4]},
 'A6': {'voce': 'AN7', 'titolo': 'Natura multi-causale', 'punti': [1, 2, 3, 4]},
 'A7': {'voce': 'AN8', 'titolo': 'I tre fattori', 'punti': [1, 2, 3, 4]},
 'A8': {'voce': 'AN9', 'titolo': 'Le quattro discipline', 'punti': [1, 2, 3, 4]},
}
ORDINE = {1: ['T1', 'A1'], 2: ['T2a', 'A2', 'T2b', 'A3', 'T2c'], 3: ['T3a', 'A4', 'T3b', 'A5'], 4: ['T4a', 'A6', 'T4b', 'A7'], 5: ['T5a', 'A8', 'T5b']}
PILLOLE = {f'R{i}': {'voce': f'P{i}', 'titolo': ARGOMENTI[i - 1][0]} for i in range(1, 6)}
