#!/usr/bin/env python3
# Mappe della prof.ssa Caputi, Laboratori 1 e 2: parole della prof, ridisegnate (CLAUDE.md §6). Genera un json per mappa.
import json, os
def B(col, *gr): return dict(colore=col, gruppi=[dict(t=t, v=v) for t, v in gr])
def R(t, col, *box): return dict(testo=t, colore=col, box=list(box))
MAPPE = {}
MAPPE['L01_M1'] = dict(etichetta='MAPPA · IL MODELLISTA', centro=dict(testo='Il modellista'), rami=[
  R('Ruolo', 'pag', B('cel', (None, ['Interpreta schizzi e disegni dello stilista', "Trasforma l'idea creativa nel modello concreto", 'Realizza l\'insieme dei pezzi necessari per il capo']))),
  R('Competenze', 'pag',
    B('men', ('Tecniche', ['Misure anatomiche', 'Merceologia tessile', 'Tecniche di assemblaggio', 'Matematica e geometria applicata ai tracciati'])),
    B('men', ('Trasversali', ['Sensibilità estetica', 'Capacità di interpretare forme e colori']), ('Digitali', ['Utilizzo dei sistemi CAD (progettazione assistita dal computer)']))),
  R('Ambiti lavorativi', 'pag',
    B('men', ('Modellista industriale', ['Soggetti standard', 'Sviluppo taglie', 'Piazzamenti']), ('Modellista sartoriale', ['Capi su misura', 'Clienti con conformazioni specifiche'])))])
MAPPE['L01_M2'] = dict(etichetta='MAPPA · FIGURINO E PROGETTAZIONE', centro=dict(testo='Figurino e progettazione'), rami=[
  R('Fonti di ispirazione', 'pag', B('men', (None, ['Ritagli di giornale', 'Web', 'Stili storici', 'Forme geometriche', 'Campana', 'Trapezio', 'Linea Y']))),
  R('Tipologie di figurino', 'pag',
    B('men', ('Di tendenza (Sketch)', ['Evoca emozioni e atmosfere', 'Proporzioni spesso alterate', 'Finalità comunicativa'])),
    B('men', ('Tecnico (Plat)', ['Rappresentazione precisa in piano', 'Base produttiva del capo', 'Variante maglieria e confezione']), ('Intermedio (Ibrido)', ['Mediazione tra creatività e produzione', 'Utilizzato per etichette e imballaggi'])))])
MAPPE['L01_M3'] = dict(etichetta='MAPPA · STRUMENTI E COSTRUZIONE DEL MODELLO', centro=dict(testo='Strumenti di lavoro e costruzione del modello'), rami=[
  R('Dotazione tecnica', 'pag',
    B('men', ('Misurazione', ['Metro a nastro', 'Metro rigido', 'Bilancia', 'Manichino']), ('Disegno', ['Mine di precisione', 'Squadre', 'Curvilinee'])),
    B('men', ('Progettazione', ['Carta modello', 'Cartoncini colorati']), ('Precisione', ['Segnatacche', 'Punteruolo', 'Trapanino']))),
  R('Metodi di realizzazione', 'pag',
    B('pag', ('Tracciato geometrico', ['Diretto → misure reali (sartoria)', 'Proporzionale → industria']), ('Modello base', ['Trasformazione di basi già collaudate']), ('Moulage', ['Modellazione tridimensionale', 'Tessuto lavorato direttamente sul manichino'])))])
MAPPE['L01_M4'] = dict(etichetta='MAPPA · ANATOMIA E STANDARDIZZAZIONE DELLE TAGLIE', centro=dict(testo='Anatomia e standardizzazione delle taglie'), rami=[
  R('Classificazione delle misure', 'pag', B('lil', ('Larghezze', ['Torace', 'Seno', 'Vita', 'Bacino']), ('Lunghezze (livelli)', ['Ascella', 'Vita', 'Inforcatura', 'Altri punti antropometrici']))),
  R('Sistema industriale italiano', 'pag', B('cel', (None, ['Taglia = semicirconferenza del torace', 'Esempio: 84 cm → taglia 42', 'Normotipo femminile: 168 cm', 'Drop 8 = differenza di 8 cm tra torace e vita']))),
  R('Norma europea EN 13402', 'pag', B('men', (None, ['Utilizzo dei centimetri', 'Intervalli di taglia standardizzati', 'Pittogrammi', 'Riduzione dei resi negli acquisti online']))),
  R('Canone di proporzione', 'pag', B('men', (None, ['Sezione aurea', 'Canone di Policleto', 'Corpo suddiviso in 8 unità antropometriche (U.A.)'])))])
MAPPE['L01_M5'] = dict(etichetta='MAPPA · TESSUTI E VESTIBILITÀ', centro=dict(testo='Tessuti e vestibilità'), rami=[
  R('Vestibilità', 'pag', B('lil', ('Concetto', ['Spazio aggiunto o sottratto alle misure anatomiche']), ('Unità di misura', ['Grado (v.v., cioè gradi di vestibilità)', '1 v.v. = 1 cm']), ('Correzioni', ['Elastan → fino a −2 v.v.', 'Lana e tessuti pesanti → fino a +2 v.v.', "Trattamenti di nobilitazione possono ridurre l'elasticità"]))),
  R('Classificazione delle fibre', 'pag', B('men', ('Naturali', ['Animali → lana, seta', 'Vegetali → cotone, lino']), ('Chimiche', ['Artificiali → viscosa', 'Sintetiche → poliestere, elastan']))),
  R('Tipologie di tessuto', 'pag', B('men', ('A navetta', ['Ordito + trama', ['Armature:'], ['tela', 'saia', 'raso']]), ('A maglia', ['Elevata elasticità', 'Maggiore comfort']), ('A rete', ['Tulle', 'Celle vuote']))),
  R('Caratteristiche per il taglio', 'pag', B('cel', (None, ["Diritto filo → parallelo all'ordito", 'Sbieco → inclinazione di 45°', 'Verso → indifferente, obbligato o semi-obbligato'])))])
MAPPE['L02_M1'] = dict(etichetta='MAPPA · CICLO SARTORIALE E PREPARAZIONE DEL TESSUTO', centro=dict(testo='Ciclo sartoriale e preparazione del tessuto'), rami=[
  R('Relazione sarto-cliente', 'pag', B('cel', (None, ['Dialogo costante', ['Scelta della vestibilità:'], ['aderente', 'morbida', 'ampia'], 'Valutazione della fattibilità del figurino']))),
  R('Rilievo misure e documentazione', 'pag', B('cel', (None, ['Presa delle misure', 'Compilazione scheda anagrafica', ['Indicazione di:'], ['materiali', 'costi', 'tempi di realizzazione']]))),
  R('Stabilizzazione del tessuto', 'pag', B('men', ('Avvolgitura', ['Panni bagnati per circa 20 ore', 'Adatta ai tessuti delicati']), ('Immersione', ['Acqua fredda e poi tiepida', 'Cotone e misti cotone']), ('Vaporizzatura', ['Ferro a vapore sul rovescio', 'Lana e fibre artificiali vegetali'])))])
MAPPE['L02_M2'] = dict(etichetta='MAPPA · PROGETTAZIONE, PIAZZAMENTO E TAGLIO', centro=dict(testo='Progettazione, piazzamento e taglio'), rami=[
  R('Sviluppo del modello', 'pag', B('cel', (None, ['Creazione del cartamodello', 'Uso di carta o cartoncino', 'Verifica tridimensionale sul manichino']))),
  R('Piegatura del tessuto', 'pag', B('men', ('Singola', ['1A → tessuto doppio, cimose sovrapposte', '1B → parzialmente doppio']), ('Doppia', ['2A → due pieghe, cimose al centro', '2B → cimose distanziate', '2C → parzialmente triplo (taglie forti)']), ('Senza piegatura', ['Capi asimmetrici']))),
  R('Piazzamento e taglio', 'pag', B('cel', (None, ['Diritto filo parallelo alle cimose', 'Segnatura con gessetto', 'Taglio manuale con forbici', 'Per tessuti scivolosi: carta resistente sotto il tessuto'])))])
MAPPE['L02_M3'] = dict(etichetta='MAPPA · CUCITURE E LAVORAZIONI A MANO', centro=dict(testo='Cuciture e lavorazioni a mano'), rami=[
  R('Attrezzatura', 'pag', B('men', (None, ['Aghi (n. 1-12)', 'Filo cucirino', 'Ditale', 'Spilli', 'Forbici']))),
  R('Cuciture temporanee', 'pag', B('cel', (None, ['Fili lenti → segnano il perimetro']), ('Imbastitura', ['Rettilinea', 'Diagonale']), (None, ["Utilizzate nella prova d'indosso"]))),
  R('Cuciture permanenti', 'pag', B('men', ('Unione e decorazione', ['Punto filza', 'Punto sella', 'Punto indietro', 'Punto impuntura']), ('Rifinitura', ['Punto sopraffilo', 'Punto mosca (o strega)', 'Punto occhiello'])), B('men', ('Orli', ['Sottopunto', 'Punto cieco'])))])
MAPPE['L02_M4'] = dict(etichetta='MAPPA · MACCHINE DA CUCIRE', centro=dict(testo='Macchine da cucire'), rami=[
  R('Macchina per cucire lineare', 'pag', B('men', ('Organi principali', ['Ago', 'Piedino premistoffa', 'Griffa', 'Crochet', 'Capsula e spolina', 'Blocco tensione'])), B('cel', ('Principio', ['Formazione del nodo al centro del tessuto']), ('Classi di punti', ['301 → punto annodato', '304 → zig-zag', 'Classe 200 → effetto mano']))),
  R('Macchina tagliacuci (TC)', 'pag', B('men', ('Funzioni', ['Cucitura', 'Taglio eccedenze', 'Sorfilatura']), ('Impiego', ['Tessuti a maglia', 'Materiali elastici', 'Fili multibava volumizzati'])))])
MAPPE['L02_M5'] = dict(etichetta='MAPPA · COMPONENTI, RIFINITURE E STIRO', centro=dict(testo='Componenti, rifiniture e stiro'), rami=[
  R('Elementi strutturali', 'pag', B('men', (None, ['Fodera → migliora comfort e vestibilità', 'Interfodera → sostiene il capo', ['termoadesiva', 'cucita']]))),
  R('Dettagli tecnici', 'pag', B('men', ('Cintura', ['Parallela a ordito o trama', 'Rinforzata con nastro fustellato']), ('Tasche', ['Interne', 'Esterne (a toppa)', 'Con pattina'])), B('men', ('Chiusure', ['Cerniere', 'Bottoni', 'Asole piane', 'Asole volanti']), ('Altri elementi', ['Passanti', 'Risvolto', 'Paramontura', 'Baschina', 'Spacco', 'Ricamo']))),
  R('Stiro', 'pag', B('men', ('Tipologie', ['Preparatorio', 'Intermedio', 'Finale']), ('Termostato', ['§• = fibre sintetiche', '§•• = lana', '§••• = lino e cotone']), ('Accessori', ['Ferro da stiro', 'Asse stiramaniche', 'Soletta protettiva'])))])
if __name__ == '__main__':
    os.makedirs('json', exist_ok=True)
    for k, m in MAPPE.items():
        m['id'] = k; json.dump(m, open('json/%s.json' % k, 'w'), ensure_ascii=False, indent=1)

# ---- mappe di sintesi: solo i titoli e i rami delle mappe della prof (nessuna parola nuova) ----
TITOLI = dict(L01='Modellistica', L02='Sartoria')
def sintesi(lez, nums, ident):
    rami = []
    for n in nums:
        m = MAPPE['%s_M%d' % (lez, n)]
        rami.append(R(m['centro']['testo'], 'pag', B('men', (None, [r['testo'] for r in m['rami']]))))
    return dict(id=ident, etichetta='MAPPA · ' + TITOLI[lez].upper(), centro=dict(testo=TITOLI[lez]), rami=rami)
SINTESI = {
  'L01_F': sintesi('L01', [1, 2, 3, 4, 5], 'L01_F'), 'L01_P1': sintesi('L01', [1, 2, 3], 'L01_P1'),
  'L02_F': sintesi('L02', [1, 2, 3, 4, 5], 'L02_F'), 'L02_P1': sintesi('L02', [1, 2], 'L02_P1')}
if __name__ == '__main__':
    for k, m in SINTESI.items(): json.dump(m, open('json/%s.json' % k, 'w'), ensure_ascii=False, indent=1)
