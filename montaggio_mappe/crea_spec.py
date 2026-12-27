# Scrive spec/MAPPA_<n>.json (disegno), segmenti_MAPPA_*.json (riquadro -> testo della voce) e testi_voci_mappe.json
import json, os
Q = os.path.dirname(os.path.abspath(__file__))
def N(i, tipo, x, y, w, titolo='', righe=(), **k): return dict(id=i, tipo=tipo, x=x, y=y, w=w, titolo=titolo, righe=list(righe), **k)
def A(da, a, dl, al, **k): return dict(da=da, a=a, da_lato=dl, a_lato=al, **k)
M = {}
M[1] = dict(titolo='Che cosa sono la nobilitazione e i pretrattamenti?', fs=38, nodi=[
  N('c', 'centrale', 440, 270, 840, 'Nobilitazione e pretrattamenti', ft=50),
  N('n', 'chiave', 110, 470, 400, 'Nobilitazione'), N('nd', 'conseguenze', 40, 660, 540, '', ['Trasforma il tessuto greggio per migliorarne:', '- estetica', '- funzionalità', '- valore commerciale']),
  N('p', 'chiave', 660, 470, 400, 'Pretrattamenti'), N('pd', 'chiave', 605, 660, 510, '', ['Preparano il materiale alle lavorazioni successive mediante ausiliari chimici.']),
  N('o', 'chiave', 1270, 470, 500, 'Operazioni principali'), N('od', 'esempi', 1140, 660, 760, '', ['- Purga → elimina impurità', '- Candeggio → ottiene il bianco puro', '- Mercerizzazione → aumenta lucentezza e resistenza', '- Bruciapelo → elimina la peluria superficiale'])],
  archi=[A('c','n','b','t'), A('c','p','b','t'), A('c','o','b','t'), A('n','nd','b','t'), A('p','pd','b','t'), A('o','od','b','t')],
  passi=[['c'],['n','nd'],['p','pd'],['o','od']])
M[2] = dict(titolo='Come avviene la tintura e quali sono i coloranti?', nodi=[
  N('c', 'centrale', 640, 532, 640, 'Tintura e coloranti'),
  N('q', 'chiave', 60, 414, 400, 'Qualità della tinta', ft=38), N('qd', 'chiave', 60, 135, 400, '', ['Dipende da:', '- affinità', '- potere coprente', '- potere migratorio', '- solidità']),
  N('s', 'chiave', 540, 414, 420, 'Coloranti sintetici', ft=38), N('sd', 'conseguenze', 510, 176, 480, '', ['- Uniformità elevata', '- Costi più contenuti', '- Possibili criticità ambientali e sanitarie']),
  N('a', 'chiave', 1250, 414, 420, 'Coloranti naturali', ft=38), N('ad', 'conseguenze', 1030, 236, 860, '', ['- Origine naturale', '- Necessitano spesso di mordenzanti', '- Maggiore impatto ambientale in alcuni processi']),
  N('t', 'chiave', 100, 655, 400, 'Tintura', ft=38), N('td', 'chiave', 60, 760, 480, '', ['Applicazione del colore tramite bagno di tintura.']),
  N('f', 'chiave', 760, 655, 400, 'Fasi possibili', ft=38), N('fd', 'date', 760, 760, 400, '', ['- In fibra', '- In nastro', '- In pasta', '- In filato', '- In pezza', '- In capo']),
  N('k', 'chiave', 1390, 655, 400, 'Classi coloranti', ft=38), N('kd', 'esempi', 1390, 752, 400, '', ['- Basici', '- Acidi', '- Diretti', '- Reattivi', '- Al tino', '- Dispersi', '- A pigmento'])],
  archi=[A('c','q','t','b', mid=506), A('c','s','t','b', mid=506), A('c','a','t','b', mid=506), A('q','qd','t','b'), A('s','sd','t','b'), A('a','ad','t','b'),
         A('c','t','b','t', mid=628), A('c','f','b','t'), A('c','k','b','t', mid=628), A('t','td','b','t'), A('f','fd','b','t'), A('k','kd','b','t')],
  passi=[['c'],['t','td'],['f','fd'],['k','kd'],['q','qd'],['s','sd'],['a','ad']])
M[3] = dict(titolo='Quali sono gli impianti di tintura e finissaggio?', fs=36, nodi=[
  N('c', 'centrale', 500, 455, 860, 'Impianti di tintura e finissaggio', ft=48),
  N('f', 'chiave', 50, 640, 540, 'Formulazione del colore'), N('fd', 'esempi', 100, 780, 440, '', ['Strumenti:', '- Colorimetro', '- Spettrofotometro']),
  N('m', 'chiave', 700, 640, 460, 'Macchinari di tintura'), N('md', 'esempi', 660, 780, 540, '', ['- Autoclavi per rocche', '- Macchine rotative per capi', '- Jet', '- Jigger']),
  N('p', 'chiave', 1270, 640, 590, 'Tipologie di tintura in pezza'), N('pd', 'esempi', 1395, 780, 340, '', ['- In corda', '- In largo']),
  N('s', 'chiave', 760, 240, 340, 'Finissaggio'), N('sd', 'date', 1420, 236, 460, '', ['Fasi:', '1. Vaporissaggio', '2. Lavaggio', '3. Asciugatura e stiro', '4. Arrotolatura'])],
  archi=[A('c','f','b','t'), A('c','m','b','t'), A('c','p','b','t'), A('f','fd','b','t'), A('m','md','b','t'), A('p','pd','b','t'), A('c','s','t','b'), A('s','sd','r','l', a_o=0.145)],
  passi=[['c'],['f','fd'],['m','md'],['p','pd'],['s','sd']])
M[4] = dict(titolo='Quali sono le tecnologie di stampa tessile?', nodi=[
  N('c', 'centrale', 470, 555, 960, 'Stampa tessile e tecnologie di stampa', ft=46),
  N('s', 'chiave', 110, 690, 340, 'Stampa tessile', ft=38), N('sd', 'chiave', 40, 785, 480, '', ['Colora solamente alcune zone del tessuto tramite pasta da stampa.']),
  N('p', 'chiave', 580, 690, 380, 'Pasta da stampa', ft=38), N('pd', 'esempi', 550, 785, 440, '', ['Contiene:', '- addensanti', '- incollanti temporanei', '- rigonfianti', '- disaeranti']),
  N('m', 'chiave', 1245, 690, 420, 'Metodi di stampa', ft=38), N('md', 'esempi', 1030, 785, 850, '', ['Diretta', '- Disegno sul tessuto bianco o chiaro', 'A corrosione', '- Elimina il colore di fondo', 'A riserva', '- Protegge alcune aree prima della tintura']),
  N('t', 'chiave', 40, 258, 330, 'Tecnologie di stampa', ft=38), N('td', 'esempi', 450, 112, 690, '', ['Artigianali', '- Stampa a mano', '- Batik', 'Industriali', '- Stampa a quadro (serigrafica)', '- Stampa a cilindro (rotativa)', 'Digitali', '- Inkjet tessile', '- Ideale per campionature e piccoli lotti']),
  N('q', 'chiave', 1190, 340, 280, 'Stampe particolari', ft=38), N('qd', 'esempi', 1530, 240, 360, '', ['- Devoré', '- Transfert', '- Chiné', '- Floccata', '- Lamine metalliche', '- Quadricromia', '- Pigmento'])],
  archi=[A('c','s','b','t'), A('c','p','b','t'), A('c','m','b','t'), A('s','sd','b','t'), A('p','pd','b','t'), A('m','md','b','t'),
         A('c','t','t','b', mid=530), A('c','q','t','b', mid=530), A('t','td','r','l'), A('q','qd','r','l')],
  passi=[['c'],['s','sd'],['p','pd'],['m','md'],['t','td'],['q','qd']])
for n, s in M.items():
    ids = [i for p in s['passi'] for i in p]; assert sorted(ids) == sorted(x['id'] for x in s['nodi'])
    json.dump(s, open(f'{Q}/spec/MAPPA_{n}.json', 'w'), ensure_ascii=False, indent=1)
V = {}   # voce -> [(mappa, riquadro, testo)]
V['MAPPA_1'] = [(1,'c','Nobilitazione e pretrattamenti.'),
 (1,'n','Nobilitazione.'), (1,'nd','Trasforma il tessuto greggio per migliorarne estetica, funzionalità e valore commerciale.'),
 (1,'p','Pretrattamenti.'), (1,'pd','Preparano il materiale alle lavorazioni successive mediante ausiliari chimici.'),
 (1,'o','Operazioni principali.'), (1,'od','Purga: elimina impurità. Candeggio: ottiene il bianco puro. Mercerizzazione: aumenta lucentezza e resistenza. Bruciapelo: elimina la peluria superficiale.')]
V['MAPPA_2'] = [(2,'c','Tintura e coloranti.'),
 (2,'t','Tintura.'), (2,'td','Applicazione del colore tramite bagno di tintura.'),
 (2,'f','Fasi possibili.'), (2,'fd','In fibra, in nastro, in pasta, in filato, in pezza, in capo.'),
 (2,'k','Classi coloranti.'), (2,'kd','Basici, acidi, diretti, reattivi, al tino, dispersi, a pigmento.'),
 (2,'q','Qualità della tinta.'), (2,'qd','Dipende da: affinità, potere coprente, potere migratorio, solidità.'),
 (2,'s','Coloranti sintetici.'), (2,'sd','Uniformità elevata. Costi più contenuti. Possibili criticità ambientali e sanitarie.'),
 (2,'a','Coloranti naturali.'), (2,'ad','Origine naturale. Necessitano spesso di mordenzanti. Maggiore impatto ambientale in alcuni processi.')]
V['MAPPA_3'] = [(3,'c','Impianti di tintura e finissaggio.'),
 (3,'f','Formulazione del colore.'), (3,'fd','Strumenti: colorimetro, spettrofotometro.'),
 (3,'m','Macchinari di tintura.'), (3,'md','Autoclavi per rocche, macchine rotative per capi, jet, jigger.'),
 (3,'p','Tipologie di tintura in pezza.'), (3,'pd','In corda e in largo.'),
 (3,'s','Finissaggio.'), (3,'sd','Fasi. Uno: vaporissaggio. Due: lavaggio. Tre: asciugatura e stiro. Quattro: arrotolatura.')]
V['MAPPA_4'] = [(4,'c','Stampa tessile e tecnologie di stampa.'),
 (4,'s','Stampa tessile.'), (4,'sd','Colora solamente alcune zone del tessuto tramite pasta da stampa.'),
 (4,'p','Pasta da stampa.'), (4,'pd','Contiene: addensanti, incollanti temporanei, rigonfianti, disaeranti.'),
 (4,'m','Metodi di stampa.'), (4,'md','Diretta: disegno sul tessuto bianco o chiaro. A corrosione: elimina il colore di fondo. A riserva: protegge alcune aree prima della tintura.'),
 (4,'t','Tecnologie di stampa.'), (4,'td','Artigianali: stampa a mano, batik. Industriali: stampa a quadro, serigrafica; stampa a cilindro, rotativa. Digitali: inkjet tessile, ideale per campionature e piccoli lotti.'),
 (4,'q','Stampe particolari.'), (4,'qd','Devoré, transfert, chiné, floccata, lamine metalliche, quadricromia, pigmento.')]
T1 = [(1,'c','Nobilitazione e pretrattamenti.'), (1,'n','Nobilitazione.'), (1,'p','Pretrattamenti.'), (1,'o','Operazioni principali.')]
T2 = [(2,'c','Tintura e coloranti.'), (2,'t','Tintura.'), (2,'f','Fasi possibili.'), (2,'k','Classi coloranti.'), (2,'q','Qualità della tinta.'), (2,'s','Coloranti sintetici.'), (2,'a','Coloranti naturali.')]
V['MAPPA_SPIEG'] = [(1,'','Rivediamo le mappe della prima parte.')] + T1 + T2
V['MAPPA_FIN'] = [(1,'','Mappa finale della lezione.')] + T1 + T2 + [
 (3,'c','Impianti di tintura e finissaggio.'), (3,'f','Formulazione del colore.'), (3,'m','Macchinari di tintura.'), (3,'p','Tipologie di tintura in pezza.'), (3,'s','Finissaggio.'),
 (4,'c','Stampa tessile e tecnologie di stampa.'), (4,'s','Stampa tessile.'), (4,'p','Pasta da stampa.'), (4,'m','Metodi di stampa.'), (4,'t','Tecnologie di stampa.'), (4,'q','Stampe particolari.')]
for k, L in V.items():
    for m, i, _ in L: assert not i or i in [x['id'] for x in M[m]['nodi']]
    if k[6:].isdigit(): assert [i for _, i, _ in L] == [i for p in M[int(k[6:])]['passi'] for i in p]
    json.dump([dict(mappa=m, nodo=i, testo=t) for m, i, t in L], open(f'{Q}/segmenti_{k}.json', 'w'), ensure_ascii=False, indent=1)
json.dump([dict(nome=k, testo=' '.join(t for _, _, t in L)) for k, L in V.items()], open(f'{Q}/testi_voci_mappe.json', 'w'), ensure_ascii=False, indent=1)
print({k: sum(len(t) for *_, t in L) for k, L in V.items()})
