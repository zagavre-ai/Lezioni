#!/usr/bin/env python3
"""Specifiche delle 4 mappe (parole della docente) + testi delle voci. Scrive spec/mappa_N.json e segmenti_MAPPA_N.json."""
import json, os
Q = os.path.dirname(os.path.abspath(__file__))
def arc(da, a, dl, al, **k): return dict(da=da, a=a, da_lato=dl, a_lato=al, **k)
def N(id, tipo, x, y, w, titolo=None, gruppi=None, **k):
    d = dict(id=id, tipo=tipo, x=x, y=y, w=w, **k)
    if titolo: d['titolo'] = titolo
    if gruppi: d['gruppi'] = gruppi
    return d
def G(t=None, *r, p=None):
    d = {'r': list(r)}
    if t: d['t'] = t
    if p: d['p'] = p
    return d
M = []
# 1 · dopo l'argomento 3 (copre gli argomenti 1, 2, 3)
M.append(dict(n=1, titolo='Quali sono le tecnologie di produzione alternative?', nota='TNT, cioè tessuto non tessuto', nota_da='n', nota_x=650, nodi=[
  N('nc', 'esempi', 40, 150, 900, None, [G(p='Materiali ottenuti direttamente dalle fibre senza filatura o tessitura.'), G('Tipologie', 'Feltri', 'TNT', 'Agocuciti')], col=[[0], [1]]),
  N('n', 'chiave', 250, 378, 480, 'Non tessuti (TNT)'),
  N('rc', 'esempi', 990, 150, 880, None, [G(None, 'Struttura con spazi vuoti'), G('Tipologie', 'Bobinet', 'Malines', 'Tulle')], col=[[0], [1]]),
  N('r', 'chiave', 1240, 378, 380, 'Tessuti a rete'),
  N('c', 'centrale', 450, 500, 1020, 'Tecnologie di produzione alternative'),
  N('a', 'chiave', 90, 646, 480, 'Tessuti accoppiati'),
  N('ac', 'esempi', 30, 756, 600, None, [G('Unione di due tessuti mediante:', 'tessitura', 'cucitura', 'fusione', 'adesivi')]),
  N('p', 'chiave', 755, 646, 380, 'Tipologie'),
  N('pc', 'esempi', 650, 756, 590, None, [G(None, 'Doubleface', 'Imbottiti', 'Laminati', 'Scoppiati (adesivo idrosolubile)')]),
  N('t', 'chiave', 1360, 646, 420, 'Tessuti a treccia'),
  N('tc', 'esempi', 1260, 756, 620, None, [G(None, 'Intreccio diagonale a zig-zag', 'Elevata elasticità trasversale'), G('Tipi', 'Piatti', 'Tubolari')])],
 archi=[arc('c', 'n', 't', 'b', mid=472), arc('n', 'nc', 't', 'b'), arc('c', 'r', 't', 'b', mid=472), arc('r', 'rc', 't', 'b'),
  arc('c', 'a', 'b', 't', mid=612), arc('a', 'ac', 'b', 't'), arc('c', 'p', 'b', 't', mid=612), arc('p', 'pc', 'b', 't'), arc('c', 't', 'b', 't', mid=612), arc('t', 'tc', 'b', 't')],
 voce=[('c', 'Quali sono le tecnologie di produzione alternative?'), ('t', 'Tessuti a treccia.'),
  ('tc:0', 'Intreccio diagonale a zig-zag, ed elevata elasticità trasversale.'), ('tc:1', 'I tipi: piatti e tubolari.'),
  ('r', 'Tessuti a rete.'), ('rc:0', 'Struttura con spazi vuoti.'), ('rc:1', 'Le tipologie: bobinet, malines e tulle.'),
  ('n', 'Non tessuti: TNT, cioè tessuto non tessuto.'), ('nc:0', 'Materiali ottenuti direttamente dalle fibre, senza filatura o tessitura.'),
  ('nc:1', 'Le tipologie: feltri, TNT, cioè tessuto non tessuto, e agocuciti.'),
  ('a', 'Tessuti accoppiati.'), ('ac', 'Unione di due tessuti mediante tessitura, cucitura, fusione o adesivi.'),
  ('p', 'Tipologie.'), ('pc', 'Doubleface, imbottiti, laminati e scoppiati, con adesivo idrosolubile.')]))
# 2 · dopo l'argomento 4
M.append(dict(n=2, titolo='Come si effettua il controllo qualità dei tessuti?', nodi=[
  N('c', 'centrale', 560, 130, 800, 'Controllo qualità dei tessuti'),
  N('a', 'chiave', 22, 320, 446, 'Controlli preliminari'),
  N('ac', 'date', 22, 450, 446, None, [G('Effettuati:', 'dal tessitore', 'dal confezionista prima del taglio')]),
  N('v', 'chiave', 530, 320, 360, 'Controllo visivo'),
  N('vc', 'esempi', 484, 450, 452, None, [G('Strumento:', 'Specula (o tribunale)'), G('Obiettivi:', 'individuazione difetti', 'marcatura', 'rammendo')]),
  N('l', 'chiave', 1180, 320, 480, 'Verifiche di laboratorio'),
  N('lc', 'esempi', 950, 450, 940, None, [G('Riduzione', 'Fili/cm²', 'Compattezza tessuto'), G('Scarto angolare', 'Perpendicolarità ordito-trama'), G('Sinuosità', 'Deviazione degli orditi'),
     G('Difetti', 'Chiarelle', 'Barrature', 'Fili mancanti', 'Smagliature'), G('Peso', 'g/m² o g/m lineare'), G('Stabilità dimensionale', 'Restringimento', 'Deformazione'), G('Pilling', 'Scala da 1 a 5', 'Test Martindale')], col=[[0, 1, 2, 3], [4, 5, 6]])],
 archi=[arc('c', 'a', 'b', 't', mid=264), arc('a', 'ac', 'b', 't'), arc('c', 'v', 'b', 't', mid=264), arc('v', 'vc', 'b', 't'), arc('c', 'l', 'b', 't', mid=264), arc('l', 'lc', 'b', 't')],
 voce=[('c', 'Come si effettua il controllo qualità dei tessuti?'), ('a', 'Controlli preliminari.'), ('ac', 'Effettuati dal tessitore, e dal confezionista prima del taglio.'),
  ('v', 'Controllo visivo.'), ('vc:0', 'Lo strumento: specula, o tribunale.'), ('vc:1', 'Gli obiettivi: individuazione difetti, marcatura e rammendo.'),
  ('l', 'Verifiche di laboratorio.'), ('lc:0', 'Riduzione: fili per centimetro quadrato e compattezza del tessuto.'), ('lc:1', 'Scarto angolare: perpendicolarità tra ordito e trama.'),
  ('lc:2', 'Sinuosità: deviazione degli orditi.'), ('lc:3', 'Difetti: chiarelle, barrature, fili mancanti e smagliature.'), ('lc:4', 'Peso: grammi al metro quadrato, o grammi al metro lineare.'),
  ('lc:5', 'Stabilità dimensionale: restringimento e deformazione.'), ('lc:6', 'Pilling: scala da uno a cinque e test Martindale.')]))
# 3 · dopo l'argomento 5
M.append(dict(n=3, titolo='Come si garantisce la sicurezza nei reparti di tessitura?', nota='dB(A), cioè decibel pesati · D.Lgs., cioè decreto legislativo', nota_da='n', nodi=[
  N('dc', 'conseguenze', 45, 152, 490, None, [G(None, 'Ipoacusia', 'Sordità', 'Affaticamento nervoso')]),
  N('d', 'chiave', 110, 344, 360, 'Possibili danni'),
  N('pc', 'esempi', 570, 193, 420, None, [G(None, 'Tappi auricolari', 'Cuffie antirumore')]),
  N('p', 'chiave', 630, 344, 300, 'Protezione'),
  N('rc', 'date', 1110, 112, 470, None, [G('Soglie:', '80 dB(A) attenzione', '85 dB(A) azione', '87 dB(A) limite')]),
  N('r', 'chiave', 1165, 344, 360, 'Rischio rumore'),
  N('c', 'centrale', 355, 470, 850, 'Sicurezza nei reparti di tessitura'),
  N('n', 'chiave', 60, 622, 300, 'Normativa'),
  N('nc', 'date', 50, 736, 320, None, [G(p='D.Lgs. 81/2008')]),
  N('m', 'chiave', 620, 622, 320, 'Microclima'),
  N('mc', 'esempi', 430, 736, 700, None, [G(None, 'Umidità > 65%', 'Temperatura > 20 °C'), G('Obiettivo', 'Ridurre rottura dei filati', 'Evitare sindrome edificio malato')]),
  N('i', 'chiave', 1360, 622, 320, 'Illuminazione'),
  N('ic', 'esempi', 1150, 736, 740, None, [G('Preferenza per:', 'luce naturale', 'integrazione artificiale'), G('Valori indicativi', '100 lux → magazzini', 'fino a 4000 lux → lavorazioni finissime')])],
 archi=[arc('c', 'd', 't', 'b', mid=440), arc('d', 'dc', 't', 'b'), arc('c', 'p', 't', 'b'), arc('p', 'pc', 't', 'b'), arc('c', 'r', 't', 'b', mid=440), arc('r', 'rc', 't', 'b'),
  arc('c', 'n', 'b', 't', mid=586), arc('n', 'nc', 'b', 't'), arc('c', 'm', 'b', 't', mid=586), arc('m', 'mc', 'b', 't'), arc('c', 'i', 'b', 't', mid=586), arc('i', 'ic', 'b', 't')],
 voce=[('c', 'Come si garantisce la sicurezza nei reparti di tessitura?'), ('n', 'Normativa.'), ('nc', 'Decreto legislativo ottantuno del duemilaotto.'), ('m', 'Microclima.'),
  ('mc:0', 'Umidità sopra il sessantacinque per cento, e temperatura sopra i venti gradi.'), ('mc:1', "L'obiettivo: ridurre la rottura dei filati, ed evitare la sindrome dell'edificio malato."),
  ('i', 'Illuminazione.'), ('ic:0', 'Preferenza per luce naturale e integrazione artificiale.'), ('ic:1', 'I valori indicativi: cento lux per i magazzini, fino a quattromila lux per le lavorazioni finissime.'),
  ('r', 'Rischio rumore.'), ('rc', 'Le soglie, in decibel pesati: ottanta, attenzione; ottantacinque, azione; ottantasette, limite.'),
  ('d', 'Possibili danni.'), ('dc', 'Ipoacusia, sordità e affaticamento nervoso.'), ('p', 'Protezione.'), ('pc', 'Tappi auricolari e cuffie antirumore.')]))
# 4 · dopo l'argomento 6
M.append(dict(n=4, titolo="Quali sono le strutture tessili e come si fa l'analisi tecnica?", titolo_w=1540, nota='LART, cioè Laboratorio Analisi e Ricerca Tessile', nota_da='r', nota_x=640, nodi=[
  N('rc', 'conseguenze', 30, 84, 1400, None, [G('Verifiche', 'Peso tessuto', 'Stabilità dimensionale dopo vaporizzo'), G('Impatto industriale', 'Stabilità dimensionale: −4% / +6%', p='Tolleranze principali:'),
     G('Il superamento delle tolleranze provoca:', 'scarti produttivi', 'problemi durante il taglio', 'difetti di misura')], col=[[0, 1], [2]]),
  N('r', 'chiave', 1470, 230, 420, 'Analisi e ricerca tessile (LART)'),
  N('c', 'centrale', 420, 386, 860, 'Strutture tessili e analisi tecnica'),
  N('a', 'chiave', 70, 496, 400, 'Confronto navetta vs maglia'),
  N('ac', 'esempi', 40, 626, 460, None, [G('Tessuti a navetta', 'Stabili', 'Resistenti', 'Facili da tagliare', 'Poco elastici'), G('Tessuti a maglia', 'Molto elastici', 'Maggiore comfort', 'Tendono a deformarsi', 'Possibile smagliatura')]),
  N('m', 'chiave', 660, 516, 520, 'Strutture della maglieria'),
  N('mc', 'esempi', 530, 626, 780, None, [G('Maglia in trama', 'Rettilinee', 'Circolari', 'Facilmente smagliabile'), G('Maglia in catena', 'Telai Raschel', 'Indeformabile', 'Indemagliabile')], col=[[0], [1]]),
  N('s', 'chiave', 1425, 516, 380, 'Armature speciali'),
  N('sc', 'esempi', 1335, 626, 560, None, [G(None, 'Derivate irregolari', 'Derivate dalle derivate', 'Esempio: Panama, Diamantina')])],
 archi=[arc('c', 'r', 'r', 'b'), arc('r', 'rc', 'l', 'r', a_o=.744), arc('c', 'a', 'b', 't', mid=478), arc('a', 'ac', 'b', 't'), arc('c', 'm', 'b', 't', mid=478), arc('m', 'mc', 'b', 't'), arc('c', 's', 'b', 't', mid=478), arc('s', 'sc', 'b', 't')],
 voce=[('c', "Quali sono le strutture tessili, e come si fa l'analisi tecnica?"), ('a', 'Confronto tra navetta e maglia.'), ('ac:0', 'Tessuti a navetta: stabili, resistenti, facili da tagliare e poco elastici.'),
  ('ac:1', 'Tessuti a maglia: molto elastici, con maggiore comfort, tendono a deformarsi, con possibile smagliatura.'), ('m', 'Strutture della maglieria.'),
  ('mc:0', 'Maglia in trama: rettilinee, circolari, facilmente smagliabile.'), ('mc:1', 'Maglia in catena: telai Raschel, indeformabile e indemagliabile.'),
  ('s', 'Armature speciali.'), ('sc', 'Derivate irregolari, e derivate dalle derivate. Per esempio: panama e diamantina.'),
  ('r', 'Analisi e ricerca tessile, LART, cioè Laboratorio Analisi e Ricerca Tessile.'), ('rc:0', 'Le verifiche: peso del tessuto, e stabilità dimensionale dopo vaporizzo.'),
  ('rc:1', 'Impatto industriale. Tolleranze principali: stabilità dimensionale, da meno quattro per cento a più sei per cento.'),
  ('rc:2', 'Il superamento delle tolleranze provoca scarti produttivi, problemi durante il taglio e difetti di misura.')]))
FIN = [('fin', 'Riguardiamo le mappe della lezione.')] + [(f'm{m["n"]}', o + ' mappa. ' + m['voce'][0][1]) for m, o in zip(M, ('Prima', 'Seconda', 'Terza', 'Quarta'))]
if __name__ == '__main__':
    os.makedirs(f'{Q}/spec', exist_ok=True); T = []
    for m in M:
        m['voce'] = [dict(id=a, testo=b) for a, b in m['voce']]
        json.dump(m, open(f'{Q}/spec/mappa_{m["n"]}.json', 'w'), ensure_ascii=False, indent=1)
    for nome, v in [(f'MAPPA_{m["n"]}', m['voce']) for m in M] + [('MAPPA_FIN', [dict(id=a, testo=b) for a, b in FIN])]:
        json.dump(v, open(f'{Q}/segmenti_{nome}.json', 'w'), ensure_ascii=False, indent=1)
        T.append(dict(nome=nome, testo=' '.join(x['testo'] for x in v)))
    json.dump(T, open(f'{Q}/testi_mappe.json', 'w'), ensure_ascii=False, indent=1)
    print([(t['nome'], len(t['testo'])) for t in T])
