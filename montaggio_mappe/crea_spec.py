#!/usr/bin/env python3
"""Mappe della prof (Lezione 07 - Mappa 1..5.png) -> spec/mappa_N.json + segmenti_MAPPA_N.json.
Struttura: centro -> titolo del ramo -> elenco, come nei PNG. Rami in alto sopra il centro, rami in basso sotto."""
import json, os
Q = os.path.dirname(os.path.abspath(__file__)); FS = 34; LH = 41
def nl(n): return n.get('nl') or max(len(c) for c in n.get('colonne', [n.get('righe', [])]))
def H(n): return 33 + LH * nl(n)
HT, HC = 74, 83   # altezza titoli di ramo, centro
def mappa(num, titolo, centro, cw, cx, alto, basso, passi=None):
    """rami: (id, tipo titolo, tipo elenco, titolo, elenco dict, x centro, larghezza titolo, larghezza elenco)"""
    ht = max(H(r[4]) for r in alto); hb = max(H(r[4]) for r in basso)
    libero = 1062 - 172 - (ht + 2 * HT + HC + hb)              # spazio per le frecce
    GAP = min(44, int(libero * .21)); gc = min(66, int(libero * .29))
    tot = ht + GAP + HT + gc + HC + gc + HT + GAP + hb; y0 = 1062 - (libero - 2 * GAP - 2 * gc) // 3 - tot
    yt = y0 + ht + GAP; yc = yt + HT + gc; yb = yc + HC + gc; yl = yb + HT + GAP
    nodi = [dict(id='c', tipo='centrale', x=cx - cw // 2, y=yc, w=cw, titolo=centro)]; archi = []
    for lato, rami in (('t', alto), ('b', basso)):
        for (i, t1, t2, tit, el, x, wt, we) in rami:
            nodi.append(dict(id=i, tipo=t1, x=x - wt // 2, y=yt if lato == 't' else yb, w=wt, titolo=tit))
            archi.append(dict(da='c', a=i, da_lato=lato, a_lato='b' if lato == 't' else 't'))
            el = dict(el); el.pop('nl', None); h = H(dict([r for r in rami if r[0] == i][0][4]))
            nodi.append(dict(id=i + '_e', tipo=t2, x=x - we // 2, y=(yt - GAP - h) if lato == 't' else yl, w=we, **el))
            archi.append(dict(da=i, a=i + '_e', da_lato=lato, a_lato='b' if lato == 't' else 't'))
    ordine = passi or [r[0] for r in basso + alto]
    spec = dict(titolo=titolo, fs=FS, nodi=nodi, archi=archi, passi=[['c']] + [[i, i + '_e'] for i in ordine])
    json.dump(spec, open(f'{Q}/spec/mappa_{num}.json', 'w'), ensure_ascii=False, indent=1)
def seg(num, s): json.dump([dict(id=i, testo=t) for i, t in s], open(f'{Q}/segmenti_MAPPA_{num}.json', 'w'), ensure_ascii=False, indent=1)
R = lambda *r, **k: dict(righe=list(r), **k)

mappa(1, 'Quali sono gli scopi, le tecnologie e la durata della nobilitazione?', 'Nobilitazione: scopi, tecnologie e durata', 960, 960,
 [('dur', 'date', 'date', 'Durata dei trattamenti', R('- Permanenti', '- Durevoli', '- Semidurevoli', '- Temporanei'), 480, 520, 420),
  ('sis', 'esempi', 'esempi', 'Sistemi produttivi', R('- Continui', '- Discontinui', '- Semicontinui'), 1290, 460, 420)],
 [('sco', 'chiave', 'chiave', 'Scopo', R('Migliorare il tessuto in base a:', '- composizione fibrosa', '- effetto finale desiderato', '- utilizzo del prodotto'), 300, 420, 520),
  ('tar', 'conseguenze', 'conseguenze', 'Target finale', R('Modificare:', '- aspetto esteriore', '- stabilità dimensionale', '- pelo', '- mano', '- usabilità del tessuto'), 960, 420, 480),
  ('tec', 'esempi', 'esempi', 'Tecnologie impiegate', R('- A umido', '- A secco', '- Fisiche (termiche e meccaniche)', '- Chimiche (resine, enzimi, ausiliari)'), 1560, 500, 660)])
seg(1, [('c', 'Nobilitazione: scopi, tecnologie e durata.'),
 ('sco', 'Lo scopo.'), ('sco_e', 'Migliorare il tessuto in base a: composizione fibrosa, effetto finale desiderato e utilizzo del prodotto.'),
 ('tar', 'Il target finale.'), ('tar_e', 'Modificare: aspetto esteriore, stabilità dimensionale, pelo, mano e usabilità del tessuto.'),
 ('tec', 'Le tecnologie impiegate.'), ('tec_e', 'A umido, a secco, fisiche, cioè termiche e meccaniche, e chimiche: resine, enzimi, ausiliari.'),
 ('dur', 'La durata dei trattamenti.'), ('dur_e', 'Permanenti, durevoli, semidurevoli e temporanei.'),
 ('sis', 'I sistemi produttivi.'), ('sis_e', 'Continui, discontinui e semicontinui.')])

mappa(2, 'Quali sono le nobilitazioni estetiche?', 'Nobilitazioni estetiche', 660, 960,
 [('ott', 'conseguenze', 'esempi', 'Effetti ottici', R('Marezzatura'), 330, 400, 380),
  ('imp', 'conseguenze', 'esempi', 'Impermeabilizzazione', R('- Ceratura', '- Oleatura', '- Gommatura'), 960, 500, 380),
  ('tri', 'conseguenze', 'esempi', 'Effetti tridimensionali', R('Increspatura', '- Crêpe', '- Crépon', '- Seersucker', 'Goffratura (froissé)', '- Motivi tridimensionali permanenti'), 1560, 520, 660)],
 [('pul', 'conseguenze', 'esempi', 'Pulizia e purezza', R('- Candeggio', '- Carbonissaggio della lana'), 330, 440, 520),
  ('luc', 'conseguenze', 'esempi', 'Lucentezza e resistenza', R('- Mercerizzazione', '- Calandratura', '- Calandratura a pillone (lino)'), 960, 540, 560),
  ('rif', 'conseguenze', 'esempi', 'Riflessione e levigatura', R('- Pressatura a costine', '- Lucidatura', '- Chintz'), 1560, 540, 460)])
seg(2, [('c', 'Le nobilitazioni estetiche.'),
 ('pul', 'Pulizia e purezza.'), ('pul_e', 'Candeggio e carbonissaggio della lana.'),
 ('luc', 'Lucentezza e resistenza.'), ('luc_e', 'Mercerizzazione, calandratura e calandratura a pillone, per il lino.'),
 ('rif', 'Riflessione e levigatura.'), ('rif_e', 'Pressatura a costine, lucidatura e chintz.'),
 ('ott', 'Effetti ottici.'), ('ott_e', 'Marezzatura.'),
 ('imp', 'Impermeabilizzazione.'), ('imp_e', 'Ceratura, oleatura e gommatura.'),
 ('tri', 'Effetti tridimensionali.'), ('tri_e', 'Increspatura: crêpe, crépon e seersucker. Goffratura, o froissé: motivi tridimensionali permanenti.')])

mappa(3, 'Quali sono i trattamenti per antirestringimento, pelo e mano?', 'Antirestringimento, pelo e mano', 800, 900,
 [('man', 'chiave', 'esempi', 'Mano del tessuto', R('- Apprettatura', '- Nanotecnologie', '- Effetto loto', '- Proprietà autopulenti e antibatteriche'), 1500, 440, 740)],
 [('lan', 'chiave', 'esempi', 'Trattamenti per la lana', R('- Cloraggio', '- Decatissaggio', '- Follatura', '- Trattamento London', '- Superwash'), 310, 500, 440),
  ('veg', 'chiave', 'esempi', 'Trattamenti per fibre vegetali', R('- Sanforizzazione', '- Ramatura', '- Trubenissaggio', '- Vaporissaggio'), 900, 600, 400),
  ('pel', 'chiave', 'esempi', 'Lavorazione del pelo', dict(colonne=[['- Cardatura', '- Garzatura', '- Spazzolatura', '- Cimatura', '- Pressatura'], ['- Elettrizzatura', '- Ratinatura', '- Bruciapelo (gasatura)', '- Smerigliatura']]), 1540, 500, 700)])
seg(3, [('c', 'Antirestringimento, pelo e mano.'),
 ('lan', 'I trattamenti per la lana.'), ('lan_e', 'Cloraggio, decatissaggio, follatura, trattamento London e superwash.'),
 ('veg', 'I trattamenti per fibre vegetali.'), ('veg_e', 'Sanforizzazione, ramatura, trubenissaggio e vaporissaggio.'),
 ('pel', 'La lavorazione del pelo.'), ('pel_e', 'Cardatura, garzatura, spazzolatura, cimatura, pressatura, elettrizzatura, ratinatura, bruciapelo, cioè gasatura, e smerigliatura.'),
 ('man', 'La mano del tessuto.'), ('man_e', 'Apprettatura, nanotecnologie, effetto loto, proprietà autopulenti e antibatteriche.')])

mappa(4, 'Quali sono i finissaggi funzionali?', 'Finissaggi funzionali', 660, 960,
 [('cla', 'chiave', 'esempi', 'Classi commerciali antipiega', R('- Lava e indossa', '- Sgocciola e asciuga', '- Easy-care', '- Non iron', '- Wrinkle free'), 1500, 620, 460)],
 [('pie', 'chiave', 'esempi', 'Gestione delle pieghe', R('- Antipiega', '- Resine ureiche', '- Pressatura permanente', '- Plissettature'), 360, 500, 480),
  ('tec', 'chiave', 'esempi', 'Trattamenti tecnici', R('- Antistatico', '- Antipilling'), 960, 460, 320),
  ('pro', 'chiave', 'esempi', 'Trattamenti protettivi', R('- Antimuffa', '- Antitarme', '- Antiscorrimento'), 1500, 480, 380)])
seg(4, [('c', 'I finissaggi funzionali.'),
 ('pie', 'La gestione delle pieghe.'), ('pie_e', 'Antipiega, resine ureiche, pressatura permanente e plissettature.'),
 ('tec', 'I trattamenti tecnici.'), ('tec_e', 'Antistatico e antipilling.'),
 ('pro', 'I trattamenti protettivi.'), ('pro_e', 'Antimuffa, antitarme e antiscorrimento.'),
 ('cla', 'Le classi commerciali antipiega.'), ('cla_e', 'Lava e indossa, sgocciola e asciuga, easy-care, non iron e wrinkle free.')])

mappa(5, 'Come si fanno il controllo qualità e la sicurezza?', 'Controllo qualità e sicurezza', 700, 960,
 [('nor', 'chiave', 'esempi', 'Norme tecniche', R('- UNI (Italia)', '- DIN (Germania)', '- ISO (internazionale)', '- EN ISO (europea e internazionale)', nl=5), 240, 380, 420),
  ('sos', 'chiave', 'esempi', 'Sostanze pericolose', R('- Formaldeide', '- Coloranti azoici', '- Silice da sabbiatura dei jeans', nl=4), 690, 440, 420),
  ('sic', 'chiave', 'esempi', 'Sicurezza sul lavoro', dict(colonne=[['Rischi', '- Calore e vapore', '- Pavimenti bagnati', '- Sostanze chimiche'], ['DPI, cioè dispositivi di protezione individuale', '- Stivali PVC (polivinilcloruro)/ nitrile', '- Occhiali', '- Mascherine', '- Aspirazione fumi']], nl=7), 1410, 480, 950)],
 [('sol', 'chiave', 'esempi', 'Solidità del colore', R('Valuta:', '- scolorimento', '- migrazione del colore', "- resistenza all'uso e ai lavaggi"), 330, 460, 580),
  ('val', 'chiave', 'esempi', 'Strumenti di valutazione', R('- Scala dei grigi', '- Scala dei blu', '- Striscia multifibra'), 960, 540, 420),
  ('lab', 'chiave', 'esempi', 'Strumenti di laboratorio', dict(colonne=[['- Crock-meter', '- Perspirometro', '- Linitest'], ['- Solarbox', '- Dinamometro', '- Martindale']]), 1530, 540, 600)])
seg(5, [('c', 'Controllo qualità e sicurezza.'),
 ('sol', 'La solidità del colore.'), ('sol_e', "Valuta: scolorimento, migrazione del colore, resistenza all'uso e ai lavaggi."),
 ('val', 'Gli strumenti di valutazione.'), ('val_e', 'Scala dei grigi, scala dei blu e striscia multifibra.'),
 ('lab', 'Gli strumenti di laboratorio.'), ('lab_e', 'Crock-meter, perspirometro, linitest, solarbox, dinamometro e Martindale.'),
 ('nor', 'Le norme tecniche.'), ('nor_e', 'UNI, in Italia; DIN, in Germania; ISO, internazionale; EN ISO, europea e internazionale.'),
 ('sos', 'Le sostanze pericolose.'), ('sos_e', 'Formaldeide, coloranti azoici e silice da sabbiatura dei jeans.'),
 ('sic', 'La sicurezza sul lavoro.'), ('sic_e', 'I rischi: calore e vapore, pavimenti bagnati, sostanze chimiche. I DPI, cioè i dispositivi di protezione individuale: stivali in PVC, cioè polivinilcloruro, o nitrile, occhiali, mascherine, aspirazione fumi.')])

T = {i: json.load(open(f'{Q}/spec/mappa_{i}.json'))['titolo'] for i in range(1, 6)}
seg('SPG', [('intro', 'Rivediamo le mappe della prima parte.'), ('1', T[1]), ('2', T[2])])
seg('FIN', [('intro', 'Ecco le mappe di tutta la lezione, una dopo l\'altra.')] + [(str(i), T[i]) for i in range(1, 6)])
json.dump([dict(nome='MAPPA_' + str(n), testo=' '.join(s['testo'] for s in json.load(open(f'{Q}/segmenti_MAPPA_{n}.json')))) for n in (1, 2, 3, 4, 5, 'SPG', 'FIN')],
          open(f'{Q}/testi_mappe.json', 'w'), ensure_ascii=False, indent=1)
