#!/usr/bin/env python3
"""Testi delle voci Kore per le mappe (solo parole della prof, numeri in lettere). Un segmento per passo della mappa
(centro, intestazione, riquadri...), poi la frase di chiusura. Scrive voci/<tag>.json (testi_voci) e segmenti.json."""
import json, os
def M(titolo, *seg): return dict(segmenti=list(seg), chiusura='Ecco la mappa intera: %s.' % titolo)
V = {}
V['L01_M1'] = M('il modellista', 'Il modellista.', 'Ruolo.',
  "Interpreta schizzi e disegni dello stilista. Trasforma l'idea creativa nel modello concreto. Realizza l'insieme dei pezzi necessari per il capo.",
  'Competenze.', 'Tecniche: misure anatomiche; merceologia tessile; tecniche di assemblaggio; matematica e geometria applicata ai tracciati.',
  'Trasversali: sensibilità estetica; capacità di interpretare forme e colori. Digitali: utilizzo dei sistemi C A D, cioè progettazione assistita dal computer.',
  'Ambiti lavorativi.', 'Modellista industriale: soggetti standard; sviluppo taglie; piazzamenti. Modellista sartoriale: capi su misura; clienti con conformazioni specifiche.')
V['L01_M2'] = M('figurino e progettazione', 'Figurino e progettazione.', 'Fonti di ispirazione.',
  'Ritagli di giornale. Web. Stili storici. Forme geometriche. Campana. Trapezio. Linea Y.',
  'Tipologie di figurino.', 'Di tendenza, Sketch: evoca emozioni e atmosfere; proporzioni spesso alterate; finalità comunicativa.',
  'Tecnico, Plat: rappresentazione precisa in piano; base produttiva del capo; variante maglieria e confezione. Intermedio, Ibrido: mediazione tra creatività e produzione; utilizzato per etichette e imballaggi.')
V['L01_M3'] = M('strumenti di lavoro e costruzione del modello', 'Strumenti di lavoro e costruzione del modello.', 'Dotazione tecnica.',
  'Misurazione: metro a nastro; metro rigido; bilancia; manichino. Disegno: mine di precisione; squadre; curvilinee.',
  'Progettazione: carta modello; cartoncini colorati. Precisione: segnatacche; punteruolo; trapanino.',
  'Metodi di realizzazione.',
  'Tracciato geometrico: diretto, misure reali, sartoria; proporzionale, industria. Modello base: trasformazione di basi già collaudate. Moulage: modellazione tridimensionale; tessuto lavorato direttamente sul manichino.')
V['L01_M4'] = M('anatomia e standardizzazione delle taglie', 'Anatomia e standardizzazione delle taglie.', 'Classificazione delle misure.',
  'Larghezze: torace; seno; vita; bacino. Lunghezze, livelli: ascella; vita; inforcatura; altri punti antropometrici.',
  'Sistema industriale italiano.',
  'Taglia uguale semicirconferenza del torace. Esempio: ottantaquattro centimetri, taglia quarantadue. Normotipo femminile: centosessantotto centimetri. Drop otto, uguale differenza di otto centimetri tra torace e vita.',
  'Norma europea E N tredicimilaquattrocentodue.', 'Utilizzo dei centimetri. Intervalli di taglia standardizzati. Pittogrammi. Riduzione dei resi negli acquisti online.',
  'Canone di proporzione.', 'Sezione aurea. Canone di Policleto. Corpo suddiviso in otto unità antropometriche, U A.')
V['L01_M5'] = M('tessuti e vestibilità', 'Tessuti e vestibilità.', 'Vestibilità.',
  "Concetto: spazio aggiunto o sottratto alle misure anatomiche. Unità di misura: grado, cioè grado di vestibilità; un grado di vestibilità uguale un centimetro. Correzioni: elastan, fino a meno due gradi di vestibilità; lana e tessuti pesanti, fino a più due gradi di vestibilità; trattamenti di nobilitazione possono ridurre l'elasticità.",
  'Classificazione delle fibre.', 'Naturali: animali, lana, seta; vegetali, cotone, lino. Chimiche: artificiali, viscosa; sintetiche, poliestere, elastan.',
  'Tipologie di tessuto.', 'A navetta: ordito più trama; armature: tela, saia, raso. A maglia: elevata elasticità; maggiore comfort. A rete: tulle; celle vuote.',
  'Caratteristiche per il taglio.', "Diritto filo: parallelo all'ordito. Sbieco: inclinazione di quarantacinque gradi. Verso: indifferente, obbligato o semi-obbligato.")
V['L02_M1'] = M('ciclo sartoriale e preparazione del tessuto', 'Ciclo sartoriale e preparazione del tessuto.', 'Relazione sarto-cliente.',
  'Dialogo costante. Scelta della vestibilità: aderente, morbida, ampia. Valutazione della fattibilità del figurino.',
  'Rilievo misure e documentazione.', 'Presa delle misure. Compilazione scheda anagrafica. Indicazione di: materiali, costi, tempi di realizzazione.',
  'Stabilizzazione del tessuto.', 'Avvolgitura: panni bagnati per circa venti ore; adatta ai tessuti delicati. Immersione: acqua fredda e poi tiepida; cotone e misti cotone. Vaporizzatura: ferro a vapore sul rovescio; lana e fibre artificiali vegetali.')
V['L02_M2'] = M('progettazione, piazzamento e taglio', 'Progettazione, piazzamento e taglio.', 'Sviluppo del modello.',
  'Creazione del cartamodello. Uso di carta o cartoncino. Verifica tridimensionale sul manichino.',
  'Piegatura del tessuto.', 'Singola: uno A, tessuto doppio, cimose sovrapposte; uno B, parzialmente doppio. Doppia: due A, due pieghe, cimose al centro; due B, cimose distanziate; due C, parzialmente triplo, taglie forti. Senza piegatura: capi asimmetrici.',
  'Piazzamento e taglio.', 'Diritto filo parallelo alle cimose. Segnatura con gessetto. Taglio manuale con forbici. Per tessuti scivolosi: carta resistente sotto il tessuto.')
V['L02_M3'] = M('cuciture e lavorazioni a mano', 'Cuciture e lavorazioni a mano.', 'Attrezzatura.',
  'Aghi, numero da uno a dodici. Filo cucirino. Ditale. Spilli. Forbici.',
  'Cuciture temporanee.', "Fili lenti: segnano il perimetro. Imbastitura: rettilinea; diagonale. Utilizzate nella prova d'indosso.",
  'Cuciture permanenti.', 'Unione e decorazione: punto filza; punto sella; punto indietro; punto impuntura. Rifinitura: punto sopraffilo; punto mosca, o strega; punto occhiello.',
  'Orli: sottopunto; punto cieco.')
V['L02_M4'] = M('macchine da cucire', 'Macchine da cucire.', 'Macchina per cucire lineare.',
  'Organi principali: ago; piedino premistoffa; griffa; crochet; capsula e spolina; blocco tensione.',
  'Principio: formazione del nodo al centro del tessuto. Classi di punti: trecentouno, punto annodato; trecentoquattro, zig-zag; classe duecento, effetto mano.',
  'Macchina tagliacuci, cioè T C.', 'Funzioni: cucitura; taglio eccedenze; sorfilatura. Impiego: tessuti a maglia; materiali elastici; fili multibava volumizzati.')
V['L02_M5'] = M('componenti, rifiniture e stiro', 'Componenti, rifiniture e stiro.', 'Elementi strutturali.',
  'Fodera: migliora comfort e vestibilità. Interfodera: sostiene il capo; termoadesiva; cucita.',
  'Dettagli tecnici.', 'Cintura: parallela a ordito o trama; rinforzata con nastro fustellato. Tasche: interne; esterne, a toppa; con pattina.',
  'Chiusure: cerniere; bottoni; asole piane; asole volanti. Altri elementi: passanti; risvolto; paramontura; baschina; spacco; ricamo.',
  'Stiro.', 'Tipologie: preparatorio; intermedio; finale. Termostato: un puntino, fibre sintetiche; due puntini, lana; tre puntini, lino e cotone. Accessori: ferro da stiro; asse stiramaniche; soletta protettiva.')
def voz(t):
    return t.replace('(TC)', ', cioè T C').replace('EN 13402', 'E N tredicimilaquattrocentodue').replace('  ', ' ').replace(' ,', ',')
def sintesi_voce(m, chiusura):
    seg = [voz(m['centro']['testo']) + '.']
    for r in m['rami']:
        seg.append(voz(r['testo']) + '.')
        seg.append(', '.join(voz(x).lower() if False else voz(x) for g in r['box'] for gg in g['gruppi'] for x in gg['v']).replace('Norma europea E N', 'norma europea E N') + '.')
    return dict(segmenti=seg, chiusura=chiusura)
NOMI = dict(L01_M1='MAPPA_1_MODELLISTA', L01_M2='MAPPA_2_FIGURINO', L01_M3='MAPPA_3_STRUMENTI', L01_M4='MAPPA_4_TAGLIE', L01_M5='MAPPA_5_TESSUTI',
            L02_M1='MAPPA_1_CICLO_SARTORIALE', L02_M2='MAPPA_2_PIAZZAMENTO_TAGLIO', L02_M3='MAPPA_3_CUCITURE_A_MANO', L02_M4='MAPPA_4_MACCHINE', L02_M5='MAPPA_5_COMPONENTI_STIRO',
            L01_F='MAPPA_FINALE', L01_P1='RCP_MAPPE_PARTE1', L02_F='MAPPA_FINALE', L02_P1='RCP_MAPPE_PARTE1')
if __name__ == '__main__':
    import sys
    sys.path.insert(0, '../../kit/tools_mappe_albero'); import albero
    for k in ('L01_F', 'L01_P1', 'L02_F', 'L02_P1'):
        m = json.load(open('json/%s.json' % k))
        V[k] = sintesi_voce(m, ('Ecco la mappa intera: %s.' % m['centro']['testo'].lower()) if k.endswith('_F') else '')
    for k, v in V.items():
        M_ = json.load(open('json/%s.json' % k)); n = len(albero.passi(M_))
        assert len(v['segmenti']) == n, (k, len(v['segmenti']), n)
    json.dump(V, open('segmenti.json', 'w'), ensure_ascii=False, indent=1)
    for lez, tag in (('L01', 'moda-laboratori-III-IV-lez01'), ('L02', 'moda-laboratori-III-IV-lez02')):
        voci = [dict(nome=NOMI[k], testo=' '.join(v['segmenti'] + ([v['chiusura']] if v['chiusura'] else [])).replace(' ,', ',')) for k, v in V.items() if k.startswith(lez)]
        os.makedirs('voci', exist_ok=True)
        json.dump(voci, open('voci/%s.json' % tag, 'w'), ensure_ascii=False, indent=1)
        print(tag, len(voci), 'voci', sum(len(x['testo']) for x in voci), 'caratteri')
