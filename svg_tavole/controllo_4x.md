# Controllo a 4× — 30 tavole SVG (controllore indipendente)

## Metodo e limiti (onesto)
- Ogni SVG è stato renderizzato a 4× con `rsvg.py`; sorgente e SVG sono stati portati alla stessa larghezza e confrontati **affiancati** (sorgente a sinistra, SVG a destra) in **4 riquadri (2×2) per tavola**, guardati con Read: 120 riquadri. Per l'effetto delle dimensioni del visualizzatore, ogni riquadro era circa 1,5× la larghezza SVG (non 4× pieno): **le misure in px sono stime a vista**, non misure strumentali.
- Misura numerica fatta solo come indice grezzo (soglia nero, dilatazione 2 px/5 px sulla scala della sorgente: percentuale di tratti della sorgente non coperti dall'SVG entro 2/5 px). Valori medi: 6-35% oltre 2 px, 2-41% oltre 5 px; i più alti (p06 60%, p17 49%, p18 36%, p38 34%) sono dovuti anche a testi/righe fini e carattere diverso, non solo a schizzi, quindi sono un indicatore, non un verdetto. Con il serif sostituito da Figtree il confronto pixel-per-pixel del testo non è significativo: ho verificato le scritte **a occhio, parola per parola** nei riquadri.
- **Non ho potuto** misurare «rette entro 1,5 px / curve entro 2 px» in modo certificabile: nelle tavole scansionate la sorgente stessa ha bordi sfumati di ±2-3 px; le rette strutturali (tabelle, rettangoli, tracciati) sono a vista entro ~1,5-3 px; le curve degli schizzi e delle sagome sono spesso oltre 2 px (anche 5-30 px).
- Raster: nessuna `<image>` negli SVG (verificato con `grep`/lo script: `<image` assente in tutti i 30).
- Tavole controllate: 30 (non 34: i file presenti in /home/user/work/svg sono p03, 06, 07, 08, 09, 12-18, 22, 25, 27-29, 31, 35-39, 41, 42, 44, 48-51).
- Gravità: **bloccante** = scritta sbagliata/mancante/inventata (non verificabile) o schizzo mancante o chiaramente diverso; **minore** = scarti di forma, font, spessori, tinte.

## Riepilogo verdetti
| Tavola | Verdetto | Motivo principale |
|---|---|---|
| p03 | OK | solo codice riga finale Tt1/Tf1 da confermare |
| p06 | DA CORREGGERE | 2 righe grigie AL2d/e/f ricostruite |
| p07 | DA CORREGGERE | lettere E A O B C E mancanti in AL4; schizzi fasi semplificati |
| p08 | OK | minori (riempimento mappa, schizzi) |
| p09 | OK | come p08 |
| p12 | OK | minori |
| p13 | OK | minori (curva G-A1 ~3-4 px) |
| p14 | OK | minori |
| p15 | OK | minori |
| p16 | DA CORREGGERE | schizzo capo e sagome sottocolletto/sopracolletto non fedeli |
| p17 | DA CORREGGERE | schizzo giacca, tracciato, sagome |
| p18 | DA CORREGGERE | testo COs3 ricostruito, schizzo pizzo, tracciato fitto |
| p22 | DA CORREGGERE | icone forbici/ferro, schizzi fasi 6-7 |
| p25 | OK | — |
| p27 | DA CORREGGERE | sagome azzurre a spigolo, tacche mancanti |
| p28 | DA CORREGGERE | sagome azzurre MA3/MA2 |
| p29 | DA CORREGGERE | testi MA4/MA5 ricostruiti; sagome |
| p31 | DA CORREGGERE | riga PO2 fuori colonna; testo PO2 ricostruito |
| p35 | DA CORREGGERE | schizzi 4a/b/c; didascalia ricostruita |
| p36 | OK | minori |
| p37 | OK | minori |
| p38 | OK | minori (Sagoma 2: bordo alto staccato, da sistemare) |
| p39 | OK | minori |
| p41 | OK | minori |
| p42 | DA CORREGGERE | testi ricostruiti, «TAGLIA AL CENTRO» inventata, testo fuori colonna, icone |
| p44 | OK | minori |
| p48 | DA CORREGGERE | schizzi ops 3-11 troppo semplificati |
| p49 | DA CORREGGERE | schizzi ops 14-18, icona ferro |
| p50 | DA CORREGGERE | schizzi molto semplificati; letture dubbie |
| p51 | DA CORREGGERE | camicie e ferro non fedeli |

**OK: 14 · DA CORREGGERE: 16.** Le tavole «OK» hanno comunque difetti minori elencati.

## Scritte ricostruite / dubbie da far confermare alla master (non verificabili sulla sorgente)
p06 (righe grigie AL2d/e/f, «c, f»), p07 («Stirare le cuciture»), p16 («sbieco aderisce»), p17 («C4 e C3» vs «G3»), p18 (COs3 passi 2-20, didascalie), p29 (MA4/MA5 passi 3, 5, 6, 8 e tassello), p31 (PO2), p35 (didascalia «Sopra, mappa e sagome…», «Cucitura lineare»), p42 (molte, incl. «TAGLIA AL CENTRO», codice «TI1»), p48 («Stirare le punte»), p50 (op. 24, 25, 28, 33), p49 («del davanti destro» vs «dei davanti destro»), p37/p39 (parole illeggibili).

---
## p03 — Tabella particolari standardizzabili
Visti i 4 riquadri 2×2 (a vista, ~1,5× la sorgente; nessuna misura numerica per le scritte).
- Scritte: tutte presenti e identiche nelle zone visibili (Colletti/COc1-5/COs1-4, Maniche MA1-7, PO1 a,b,c/PO2, SP1-2, SC1 a,b,c/SC2/SC3, Tt1/Tt2…). Carattere diverso (Figtree al posto del serif): minore.
- DUBBIO (minore): ultima riga in basso, codice «Tt1» nell'SVG; nella sorgente la terza riga delle tasche ("3) Tasca a doppio filetto") ha il codice che a vista sembra «Tf1» (la riga è tagliata dal bordo della sorgente). Da decidere dalla master (il log A dice «Tt1» come in sorgente: non confermo).
- Etichette «SUL WEB»: posizione entro ~3-5 px (a vista), colore rosso corretto.
- Colori: arancio/pesca originali OK. Niente `<image>`. Riga finale tagliata anche in sorgente (non è colpa dell'SVG).
- Retta/linee tabella: entro ~1-2 px a vista.
**Verdetto: OK** (minori: font, ultima riga Tf1/Tt1 da confermare).

## p06 — AL2 + varianti di AL2
Visti 4 riquadri della prima metà + 4 della seconda (a vista).
- Scritte corrette dal disegnatore: «Aspesio»→Aspetto, «Piagare/Piegura», «Per la varianti b. c. e. f»→«Per le varianti b, c, e, f». OK.
- DUBBIA/INVENTATA (maggiore): nelle varianti AL2d/e/f le due righe grigie sotto il titolo sono illeggibili nella sorgente («Esogulhille con tasanto verita dinfiie e senza roveccic c cm leasálto double face»): l'SVG riporta una frase plausibile («Eseguibile con tessuto uguale diritto e senza rovescio o con tessuto double face»). È una ricostruzione, non una trascrizione: va confermata dalla master.
- DUBBIO (minore): «Per le varianti c, f» (sorgente «c. 1»), lettura ragionevole ma incerta.
- Schizzi: sagome dei capi con bordo ondulato a sinistra: nell'SVG le onde sono più regolari/ampie dell'originale (scarto a vista 4-8 px sulle curve), bottoni a losanga e graffette (aghi) semplificati; in AL2d la riga verticale della sorgente è una sola, nell'SVG è doppia (minore). Mappa AL2 (rette con lettere G E C A / H F D B) fedele, rette entro ~2 px.
- Colori: azzurro dei capi, arancio titoli, pesca intestazioni: OK. Nessun `<image>`.
**Verdetto: DA CORREGGERE** solo per la frase ricostruita sotto AL2d/e/f (non verificabile) — il resto OK con minori.

## p07 — AL3 e AL4 (mappe e cicli)
Visti 4 riquadri (a vista).
- Testi AL3/AL4 e tabelle dei cicli: presenti e uguali (refusi corretti: «Contro davanti», «preamgorla», «Sonere la cuetture»→«Stirare le cuciture» lettura incerta, «Moccaggio»→montaggio, «ssterna»→esterna). Nel titolo AL3 «FORMATO DA UN PEZZO UNICO» uguale.
- **BLOCCANTE:** AL4, riquadro «Mappa e industrializzazione delle sagome»: nella sorgente la mappa porta le lettere **E, A, O, B, C, E** (azzurre) accanto al segmento: nell'SVG mancano (confermato anche dal log B). AL3 invece le ha (E, A, O, B, C, E).
- **Maggiore:** schizzi delle fasi AL3 (1-4) e AL4 (1-4) molto semplificati: mancano le frecce nere (fase 2 AL3, fasi 2-4 AL4), le linee rosse di cucitura, i bordi doppi e le pieghe; la forma dei capi non corrisponde (scarto 10-20 px a vista).
- Sagome in basso nelle mappe: bordo doppio rosato della sorgente reso con un solo contorno rosso (AL3) o scuro (AL4); colore del contorno diverso (sorgente rosa/bordeaux chiaro, SVG rosso pieno): minore. AL4: mappa senza contorno cucitura interno (log B).
- Piccoli capi «Aspetto grafico» AL3a/b e AL4a/b: bordo ondulato semplificato, losanghe nere ok.
**Verdetto: DA CORREGGERE** (lettere mancanti in AL4 + schizzi fasi troppo semplificati).

## p08 — AL5 (parte alta di una tavola, stessa grafica di p09)
Visti 4 riquadri (a vista).
- Scritte: tutte presenti; testi leggibili e uguali («Ampiezza del sormonto e riportata all'interno», «Aprire il davanti e inserire…», «Piegare e stirare sulla prima serie di tacche (segmento GH) il diritto sul rovescio», cicli 1-4, «Ferro da stiro / Macchina lineare punto 301»). «CANMONEINO»→CANNONCINO corretto. Mappa: lettere I G A C E / L H B D F presenti.
- Mappa: rette verticali e armholes entro ~2-3 px a vista; MANCA il riempimento beige (#F5EFE4 circa) del capo nella mappa (la sorgente ha il capo riempito di crema, l'SVG solo contorno): colore, minore.
- Schizzi AL5a/AL5b «Aspetto grafico»: forma generale e bottoni ok ma il profilo ondulato sinistro è meno irregolare e i simboli della piega (graffetta) sono rifatti diversamente (la sorgente ha un'ansa arrotondata con asta e tratto; l'SVG un rettangolo con goccia): scarto 5-10 px, minore.
- Schizzi delle 4 fasi: presenti, ma senza l'ansa/ricciolo in basso (fasi 1-3) e con il bordo alto della fase 4 ad arco anziché frastagliato: minore/maggiore (forme semplificate).
- Il riempimento di fondo è crema (#FCFAF5) come nella sorgente.
**Verdetto: OK** (minori: riempimento mappa, schizzi semplificati).

## p09 — AL5 (stesso foglio di p08, ritaglio diverso)
Vale tutto quanto detto per p08 (4 riquadri visti a vista, stesse scritte, stesse semplificazioni). In più: la prima riga del ciclo e le celle sono disallineate di ~3-4 px rispetto alla sorgente (altezze riga 1 e 3 diverse), minore.
**Verdetto: OK** (minori: riempimento crema della mappa mancante, schizzi semplificati).

## p12 — COc1 colletto alla coreana
Visti 4 riquadri (a vista).
- Scritte: presenti e uguali (A, AB, AC BD, AE, BF, FF1, DG, GG1 con misure 0,5/4/2/1,5 cm; «Unire i punti F1 ed E. Unire i punti F1, D, G1 e C.»). «DF» sulla sagoma più piccola della sorgente (corpo ~7 px SVG vs ~14 px sorgente): minore.
- Schizzo del capo: nella sorgente zip con dentini e riempimento grigio chiaro nel colletto; nell'SVG linea unica spessa: minore; contorni spalle/colletto entro ~3 px.
- Tracciato: punti e lettere (G, G1, D, F, F1, B, E, A, C) e tratteggi rossi fedeli (a vista ≤2 px); colore azzurro/grigio lettere OK. Sagoma azzurra (#0BB5EA) fedele nella forma (≤2-3 px).
**Verdetto: OK**

## p13 — COc3 colletto a camicia con solino e vela separati
Visti 4 riquadri (a vista).
- Scritte: tutte presenti e uguali (AB 8 cm, AA1 3,5 cm, B1B2 3 cm, A1B2 1 cm, BC, BE, F, FF1 0,5, CG 2,5, CH GI 1,5, DD1 1 cm, D1D2 1 cm…). Nessun refuso corretto.
- Minore: corpo del testo non uniforme nell'SVG (alcune righe a carattere più grande: «colari tra loro.», «la vestibilità.», altre in condensato più piccolo: «Punto mediano del segmento», «perpendicolare al segmento D1G»): l'aspetto non è omogeneo come nella sorgente.
- Tracciato: curva G–A1 con un piccolo gomito a ~x=1240-1270 (sorgente liscia): scarto ≈3-4 px sulla scala sorgente, oltre i 2 px consentiti (minore). Altre rette/curve ≤2-3 px a vista.
- Sagome azzurre: bordo con filetto grigio (nella sorgente senza) minore.
- Schizzo camicia: ok per posizione; è netto invece che con la sfumatura della sorgente.
**Verdetto: OK** (minori)

## p14 — COc4 colletto montante con piccola vela
Visti 4 riquadri (a vista).
- Scritte: tutte presenti e uguali; «Entitá»→«Entità» corretto (visibile: «Entità scollo dietro»). Misure 6, 0.7, 5, 3.5 cm come sorgente.
- Minore: righe con corpo non omogeneo (come p13).
- Schizzo del capo: colletto/cravatta e spalle semplificati; contorni scarto 4-8 px a vista (V del collo, linee verticali del busto), manca la linea interna del colletto a destra.
- Tracciato: curva A–F e D1–E–B e sagoma azzurra entro ~2 px a vista (buone); punti e tratteggi rossi ok.
**Verdetto: OK** (minori)

## p15 — COc5 colletto piatto (COc5a rotondo, COc5b a punta)
Visti 4 riquadri (a vista).
- Scritte: tutte presenti e uguali (1-5, «COc5a Colletto piatto rotondo», «COc5b Colletto piatto a punta», «Tracciato», «Sagoma»). Carattere: serif (Times) → Figtree: minore. Nessun refuso corretto.
- Schizzi COc5a/COc5b: forma del busto e delle punte ok; nel COc5a la linea interna del colletto tondo e il «foglietto» centrale della sorgente sono resi in modo diverso (arco con tratteggio + un'asticella), scarto 8-12 px a vista; il bordo basso ondulato della sorgente (a onda) è dritto o quasi nell'SVG. Minore/maggiore.
- Tracciato e sagoma: rette/curve entro ~2-3 px a vista; sagoma azzurra (#00A9DE circa) fedele; tratto sfumato (curva che svanisce) reso in grigio pieno (log C/A lo dichiarano): minore.
- Colore fascia titolo: sorgente pesca chiaro, SVG leggermente più saturo: minore.
**Verdetto: OK** (minori)

## p16 — COs1 colletto con lunetta o Burberry
Visti 4 riquadri (a vista).
- Scritte: presenti, equivalenti a quelle della sorgente (refusi corretti: «Per Il»→«Per il», «del segmenti»→«dei segmenti», «apporte»→«apportare», «di une tacche»→«di due tacche», «ai colletto»→«al colletto», «abieco aderiece»→«sbieco aderisce» lettura dubbia). Il segno «≡» della sorgente è reso «=»: minore. Righe troncate in sorgente («e A. Dal…») lasciate come in sorgente: ok.
- Minore: corpo del testo non omogeneo (alcune righe condensate più piccole: «tendendo 3 mm di lentezza solo su…», «mento B3-E2 sommata al segmento…», «Punto mediano del segmento…»).
- **Maggiore (schizzo sbagliato):** «Aspetto grafico»: la sorgente è un busto di giacca/camicia con colletto a punte, zip e spalle; l'SVG disegna una forma a cupola/cappello con due archi: NON è lo stesso disegno (scarto di decine di px).
- **Maggiore:** «Sagoma del sottocolletto» e «Mappa del sopracolletto» (azzurra): contorno inferiore diverso: la sorgente ha una curva morbida di raccordo, l'SVG ha un diagonale + semicerchio ("pancia") con gradino netto: scarto 15-30 px a vista. «Particolare tecnico…» e «Mappa del sopracolletto» (contorni con offset rosso): lunetta e raccordo diversi di ~10-20 px (log A dichiara ±5 px, a vista è di più).
- Tracciato Burberry (punti C2 C1 A, B3 B2 B1, E2 E1 E, C3 C4 D): lettere presenti e uguali, linee principali entro ~2-3 px a vista; la curva C2-C3-C4-D differisce di ~4-6 px; tratteggi rossi ok.
- Colori OK (arancio scuro, azzurro #14B0E4 circa, crema del capo).
**Verdetto: DA CORREGGERE** (schizzo del capo e sagome sottocolletto/sopracolletto non fedeli)

## p17 — COs2 colletto sportivo con piccolo revers per monopetto
Visti 4 riquadri (a vista).
- Scritte: presenti; refusi corretti elencati nel log A (Ricoplare→Ricopiare, legger))→leggeri, pesenti→pesanti, dirlito→diritto, Enea→linea, conlerire→conferire, intereezione→intersezione, traccleto→tracciato, maggiorario→maggiorarlo; verificati a vista nei riquadri: ok. Il segno «≡» della sorgente è reso «=». Etichetta dubbia «C4 e G3» letta «C4 e C3» (lettura plausibile, da confermare). Lettere tracciato (G1, A2 A1 A, B1 B, C4, C1, DF D, E, E1, G, C) presenti.
- Minore: nella colonna del testo etichette (A1 A2 E E1, D1, B B1…) in Figtree bold: OK.
- **Maggiore (schizzo non fedele):** «Aspetto grafico»: giacca monopetto con colletto/revers: la sorgente ha spalle arrotondate, maniche con cuciture e fianchi sagomati a curve; l'SVG ha una sagoma a campana con spalle spioventi dritte, orlo dritto e linee diverse: scarto 15-40 px a vista, manca la manica con piega a sinistra, la forma del revers è simile solo in grandi linee.
- **Maggiore:** tracciato grande (A…E, DF, D, E1): il profilo destro (scollo/giromanica) nell'SVG ha un gomito concavo e una "spalla" più alta; la sorgente ha una curva più morbida (scarto 10-20 px). Il segmento obliquo rosso (A→C1) e il fascio di linee rosse tratteggiate è presente ma con inclinazione diversa (scarto ~10 px). In alto, l'angolo fra G1-B1 e il lato obliquo sinistro: la sorgente ha le linee G1–A2 più verticali.
- **Maggiore:** sagome azzurre (sottocolletto, sopracolletto) e «Mappa del sopracolletto»: contorno inferiore diverso (la sorgente ha una curva concava ad S con intaglio; l'SVG è un poligono con tratto diritto e un solo piccolo intaglio): scarto 10-20 px.
- Colori OK.
**Verdetto: DA CORREGGERE** (forme di schizzo, tracciato e sagome troppo lontane; testo OK)

## p18 — COs3 (colletto scialle) + COs4 (colletto montante)
Visti 4 riquadri (a vista; la tavola è larga, i riquadri coprono ~metà colonna ciascuno).
- **COs4**: testo presente e fedele; refusi corretti (Alooao→Altezza, tracciando, perpendicolare, scollo, parallela, segmento, intersezione, armoniose, punto). «DE./AC» lasciato. Lettere tracciato (A, B, C, D, E, E1, F, F1, G, G1, G2) presenti e uguali; sagome azzurre fedeli entro ~3 px (curva inferiore del sottocolletto leggermente diversa). Minore: righe «F» / «Unire i punti B, E1, F1 e D» in corpo diverso; schizzo del colletto semplificato (nodo/bottone nero più grande, contorni a spigoli).
- **COs3 — testo ricostruito (bloccante: scritte non verificabili):** il testo sorgente è in gran parte deformato dal generatore. L'SVG riporta una versione «pulita» ma ricostruita: passo 2 «è stato collocato pari a 2,3 tra torace e vita», passo 3 «Entità segmento A2-A3 = 2,3 cm» (sorgente illeggibile «anrmcedo»), passo 4 «unendo i punti E e A5», passi 10-20 con sigle di segmento (E-E3, V-V2, Z-Z1, V2-V3, A3-V…) a lettura dubbia; didascalia «Tracciato del colletto scollato con pretenda scollatura» riportata come «…con pretenda scollatura.» (nell'SVG è «scollatura», diverso dalla sorgente «scollatera/scollatura»: a vista); testo di «Sagoma del colletto»: «Il sopracolletto è la 68° o può essere in due parti o come punta sacca» riportato come ricostruzione. NON sono scritte «identiche»: vanno confermate dalla master (probabile necessità di verificare con il PDF originale della prof).
- **Maggiore:** schizzo del capo in pizzo (COs3 Aspetto grafico): la sorgente è un bolero a scialle con motivo a pizzo e bordo scalloppato, l'SVG è una silhouette rosata con due archi e bordi a tratteggio: forma e dettagli molto diversi (scarto 20+ px).
- **Maggiore:** tracciato COs3 (molto fitto): nell'SVG mancano molte linee sottili/rettangoli tratteggiati nella parte bassa (blocchi di rettangoli rossi tratteggiati sotto A2/Z1 e le rette grigie del telaio a sinistra), le curve esterne (V1-V2-V3-A4, Z3-Z2-E) deviano di ~8-12 px; lettere E4 E2 E1 A1 Z3 Z2 Z1 V1 V2 V3 A4 A2 presenti, ma «V» grigia e «Z» a posizioni leggermente diverse (±5 px).
- Sagoma azzurra (COs3): contorno destro/alto diverso di ~5-8 px.
**Verdetto: DA CORREGGERE** (testo COs3 ricostruito/non verificabile; schizzo e tracciato COs3 semplificati)

## p22 — Ciclo di confezione COc2 (9 fasi)
Visti 4 riquadri (a vista).
- Scritte: tutte presenti e uguali (titolo «CICLO DI CONFEZIONE: COLLETTO COc2», fasi 1-9, attrezzature «Ferro da stiro / Matita evanescente / Spilli / Macchina lineare / Forbici / Mani», nota finale «Con l'apposita attrezzatura è possibile stirare aprendo le cuciture (fase 7) e rivoltare il colletto (fase 8) in una sola azione.»). Nessun refuso. Carattere serif→Figtree; minore: nella cella 6 la seconda riga è più piccola della prima (corpo non omogeneo).
- **Maggiore:** icone: le forbici della fase 6 sono state rese come una «X» con punta a freccia (sorgente: forbici con anelli e triangolino nero); il ferro da stiro della fase 7 è un blob grigio (sorgente: ferro con piastra e manico, icona con simbolo). Sono schizzi non fedeli.
- **Maggiore/minore:** schizzi delle fasi: la sagoma del colletto nell'SVG ha lembo inferiore con punta a «V» centrale e doppio contorno assente (la sorgente ha un doppio bordo con onda morbida): scarto 5-10 px; in fase 6 e 7 la forma è diversa (fase 7 sorgente: colletto con una mano che stira in orizzontale con curva; SVG: forma a trapezio con intaglio). Tacche/trattini ok.
- Colori OK (fascia arancio, fondo crema del colletto, tratteggi rossi).
**Verdetto: DA CORREGGERE** (icone forbici/ferro e forme fasi 6-7)

## p25 — Tre maniche (camiceria, capospalla, raglan) + schema giromanica/cupola/sottobraccio
Visti 4 riquadri (a vista; ottima corrispondenza).
- Scritte: tutte presenti: «giromanica», «cupola», «sottobraccio», «A», «B», «sopramanica», «sottomanica», «spalla», didascalie delle tre maniche. Differenza voluta: la sorgente ripete la riga «e sottobraccio ampio.» in fondo alla didascalia della manica da camiceria; l'SVG la toglie (refuso della sorgente, dichiarato nel log A): ok, da confermare dalla master. Virgolette «speciale» tipografiche: ok.
- Curve/rette: cupola (grigia #D3D3D3), sottobraccio rosso tratteggiato, manica sopramanica (rosso mattone), sagome spalla/davanti: scarto a vista ≤2-3 px; il tratteggio rosso è più fine di quello della sorgente (minore). «giromanica» su arco: leggermente più alto di ~5 px.
- Colori originali rispettati. Nessun `<image>`.
**Verdetto: OK**

## p27 — MA1 manica cortissima con fondo anatomico
Visti 4 riquadri (a vista).
- Scritte: presenti e uguali (passi 1-11, «Paramontura», A A1 A2 B B1 B2 B3 C C1 C2 C3 C4, «Mappa», «Sagome», titoli). «inviare» e il segno «–» come in sorgente. Nessun refuso corretto.
- Mappa: cupola e lettere ok (curva entro ~3 px; lettere A2, C3, B3, C4 spostate di 3-6 px). **Manca la linea piena grigia di base** sotto il trapezio rosso tratteggiato (sorgente: base grigia continua a y≈228 del riquadro in basso): minore.
- **Maggiore (sagoma):** la sagoma azzurra della cupola ha fianchi con spigoli e lati quasi dritti (scarto fino a 10-15 px dalla curva a campana della sorgente); mancano le tacche (3 piccoli intagli: in cima e sui due lati) e il contorno grigio scuro; la sagoma del fondo (sottile, a destra) non ha il contorno e ha profilo meno ondulato (scarto ~5-8 px).
- Schizzo del capo (manica corta): forma generale ok, ma bordo destro ondulato (sorgente irregolare) reso con onde regolari; il doppio bordo della cuffia presente: scarto 5-10 px, a vista. Minore.
- Colori OK (arancio, pesca, azzurro #00A9E4).
**Verdetto: DA CORREGGERE** (sagome azzurre non fedeli: tacche mancanti, contorni a spigolo) — se si accetta la semplificazione dichiarata, restano solo minori.

## p28 — MA2 manica corta + MA3 manica a tre quarti
Visti 4 riquadri (a vista; la sorgente ha ~45% di bianco in alto, riprodotto).
- Scritte: presenti e uguali nei passi visibili; refusi corretti: «Snitlà»→Entità, «a:incontrare»→a incontrare, «cupola. i punti»→«cupola, i punti», «riportatla»→riportarla (corretto: «riportarla» ✓.). «Mappe»/«Mappa» e «Sagoma/Sagome» ok. Corpo del testo del metodo più grande nella sorgente: l'SVG è ridotto (minore, dichiarato nel log B).
- **Maggiore (forme):** MA3 «Sagome» (due sagome azzurre: sopramanica e sottomanica): nell'SVG i contorni sono poligonali, con spigoli e profili laterali scostati di 10-20 px; la sorgente ha curve morbide, tacche e un bordo grigio. MA2 sagoma azzurra (cupola) con fianchi a spigolo invece che a campana (scarto ≈8-10 px) e senza i piccoli intagli grigi.
- Mappa MA2: cupola con una «gobba» a sinistra non presente nella sorgente (scarto ~8 px). Mappa MA3: curve ok entro ~3 px; lettere A, A2, A1, A3, D1, E1, B, C, D, E presenti.
- Schizzi del capo (giacca di MA3, profilo MA2): semplificati; profilo ondulato a sinistra reso con tratto doppio più marcato (nell'SVG appare come una linea spessa a bordo sinistro dell'area MA3, non presente nella sorgente a quel punto): minore/maggiore.
- Non ho potuto verificare a 4× le eventuali tabelle MA4/altre fuori dai riquadri visti: **a vista**, il riquadro in alto a sinistra è vuoto in entrambe.
**Verdetto: DA CORREGGERE** (sagome azzurre MA3/MA2 non fedeli)

## p29 — MA4 manica lunga a chimono con tassello + MA5 manica raglan in due pezzi
Visti 4 riquadri (a vista; sorgente con testo molto degradato).
- **Scritte ricostruite (da confermare, a vista non verificabili):** il testo sorgente di MA4 e MA5 è fuso/illeggibile in vari punti; l'SVG riporta una versione pulita. Punti dubbi (già nel log B) che confermo a vista:
  - MA4 passo 6: sorgente «Unire i punti G ÷ G5/G6» (lettura incerta) → SVG «G e G1»;
  - MA4 passo 3: «S alla spalla, G al bordo ascellare del dietro» → «dietro» ricostruito; passo 8 «Unire i punti G3 e G4» (nella sorgente la mappa ha G, G1, G4: probabilmente G e G1 / G1 e G4; incoerenza della sorgente);
  - MA4 «Per il tassello» passo 1: «Posizionare due segmenti perpendicolari tra loro e assegnare al tassello il punto A» ricostruito; passo 2 «stessa entità segmento G-G4», passo 3 «A1-A3, A1-A4, A3-A2 e A2-A4 = stessa entità segmento G4-G3»: sigle dubbie;
  - MA5 passo 3: «Assegnare i punti A e F allo scollo» (sorgente «allo arello/areello»), passo 5 «S-S1 = 1.5-5 cm» (sorgente «5-S1», numero finale 5 o 8 illeggibile), «(maniera spuntata)» → «(maniera spuntata)» assente nell'SVG: vedi sotto, passo 8 «A2 = punto mediano del segmento CH-A1».
- Verifica didascalie/etichette di mappa: A1 S CH G G1 G4 A2 A3 A4 A1/A2 presenti; MA5: S1 S F A2 CH presenti, ma **mancano/diverse**: nella mappa MA5 la sorgente ha la manica con una mezza linea piena grigia più lunga e «S1 F» a coppie ravvicinate in alto a destra; l'SVG ha le stesse lettere ma un tratteggio rosso diagonale con inclinazione leggermente diversa (±5 px). Nel passo 5 di MA5 l'SVG scrive «(maniera spuntata)» come «(manie-ra spuntata)»: coincide.
- **Maggiore (forme):** sagome azzurre: MA4 «Sagome del dietro e del tassello» — nella sorgente curva di spalla morbida e incavo tondo; nell'SVG spalla a spigolo e incavo semicircolare diverso (scarto 10-15 px); MA5 «Sagoma della manica / del dietro»: contorno a spigolo con incavo diverso, la manica nell'SVG ha un lato dritto, la sorgente una linea curva (scarto 8-12 px).
- Schizzi del capo («Aspetto grafico»): MA4 e MA5 sono simili come forma ma semplificati: bordo ondulato destro più regolare, la riga curva interna (MA5) resa come un unico tratto spesso; scarto 5-8 px; manca il piccolo trattino sul bordo (MA4, a sinistra: presente) ok.
- Colori OK (arancio scuro #B5532B, azzurro #00A8DC, crema).
**Verdetto: DA CORREGGERE** (testi in parte ricostruiti e non verificabili; sagome azzurre non fedeli)

## p31 — PO1 polsini semplici (a, b, c) + PO2 polsino doppio
Visti 4 riquadri (a vista).
- Scritte: presenti; refusi corretti: «POLSINIS EMPLICI»→«POLSINI SEMPLICI», «costrure de polsino»→«Per costruire il polsino», «arrotoddata»→«arrotondata», «l'altezza, è variabile»→«L'altezza è variabile». Misure «18+1,5+1,5 = 21 cm» ok. Etichette PO1a/b/c, «Tracciato PO1a/b/c», «Sagoma PO1a/b/c», «Tracciato», «Sagoma» ok.
- **Maggiore (layout):** PO2, colonna «Costruzione del tracciato»: la riga «la stessa altezza e il doppio del polsino.» **esce dalla colonna** e attraversa la linea verticale di separazione (circa ai x=1230-1285 del riquadro): scritta tagliata/sovrapposta alla cornice. Nella sorgente il testo sta nella colonna.
- **DUBBIO (bloccante per la fedeltà del testo):** testo di PO2 ricostruito: sorgente «Per costrure del polsino doppio, occorre un rettangolo avente la stessa un rettangola avente la stessa e il doppio dil polsino. Se l'Iltezza è elevata, occorre considerare una larghezza superiore perché va a coprire una parte di braccio di dimensioni superior.» → SVG «occorre un rettangolo avente la stessa altezza e il doppio del polsino…». Il significato è ipotizzato (log B); da far confermare. Anche nella sorgente le due etichette «Tracciato» sono ripetute (probabile errore del libro, mantenuto).
- Schizzi (PO1a/b/c, PO2): PO1a ok per posizione e bottone; il bordo alto ondulato della sorgente (a onde fitte con piccoli pieghe/«petali» sul polsino) è reso come un arco liscio; PO1c: la forma superiore e i piccoli ricci sul polsino assenti. PO2: schizzo semplificato (tratteggi e punti mancanti), scarto 8-15 px.
- Sagome azzurre (PO1a/b/c, rettangolo): colore e forma OK entro 2 px; font del testo bianco serif→Figtree.
**Verdetto: DA CORREGGERE** (riga PO2 che esce dalla colonna; testo PO2 ricostruito)

## p35 — SC1 spacco vis a vis parallelo (ciclo di confezione + mappa)
Visti 4 riquadri (a vista; la tavola è tagliata a destra nella sorgente: SC1 e il ciclo 4c arrivano al bordo).
- Scritte: presenti; testi ricostruiti dal degrado e corretti: «cuoltura/erlo»→cucitura/orlo, «alho»→fino, «stitara ela»→stirare sia, «mede»→modo, «piogatora»→piegatura, «dits tucche»→due tacche, «dezouo»→devono, «Per l'mdastotalizaazione»→Per l'industrializzazione, «prediaporre»→predisporre, «anch'easo»→anch'esso, «sucœsssiva»→successiva, «Cucitura lineare». **Nota:** nell'SVG la didascalia «Sopra, mappa e sagome spacco vis a vis parallelo. / A destra, sagome tagliate spacco vis a vis parallelo.» è ricostruita in 2 frasi da un testo ripetuto/corrotto nella sorgente (4 righe: «Sopra, mappa e sagome spacco via a via parallelo. / Sopra a vis parallelo: / A destra, sagome tagliate…» ripetuta): lettura a vista non verificabile al 100%; da confermare.
- «Macchina lineare» nella cella attrezzatura della fase 4c (SVG «Macchina lineare» vs sorgente «Macchina llneare/lineare», ok). «Cucitura lineare» in fase 2: la sorgente dice così (forse «Macchina lineare»): mantenuto come sorgente.
- **Maggiore (schizzi):** schizzi delle fasi 1-4c: le sagome dei pantaloni sono presenti ma semplificate: nella fase 1 il bordo ondulato in fondo (orlo a «sega») e la linea orizzontale superiore con trattini laterali sono simili, ma nelle fasi 3, 4a, 4b, 4c mancano gli orli ripiegati a due righe e il piccolo gancio laterale (4b: l'SVG ha un angolo di orlo sulla gamba destra che nella sorgente non c'è); la fase 4c nell'SVG manca l'orlo piegato in fondo (le due gambe terminano dritte, nella sorgente ci sono orli a punta inclinata, ~12-20 px di scarto). Aspetto grafico: il bordo alto è a puntini (tratteggio) invece che «a sega».
- Mappa/sagome (in alto a destra): rette entro ~2-3 px, ma la sorgente ha due coppie di sagome con righe verticali doppie; nell'SVG ci sono 2 gruppi simili ma le linee interne mancano parzialmente (a destra, riga verticale con piccolo gancio presente).
- Colori OK (arancio #E87722, pesca).
**Verdetto: DA CORREGGERE** (schizzi delle fasi semplificati: orli piegati 4a/b/c; didascalia ricostruita)

## p36 — SC2 spacco vis a vis scostato (costruzione, mappa e sagome)
Visti 4 riquadri (a vista; ottima corrispondenza).
- Scritte: tutte presenti e uguali; corretto «Conglungere»→«Congiungere» (passo 3). «A-B, A-C 1.5-2 cm, B-B1 = 4 cm, B1-B2 = 4cm, C-C1 = 4 cm, C-C2 e C1-C3 = 4 cm», «fondo del capo C1», lettere B2 B1 B C A C1 C2 C3: presenti (lettere nella mappa 1-3 px di scarto). Carattere serif→Figtree.
- Rette (mappa rossa, rettangolo): entro ~2 px a vista. Curve del bordo ondulato sinistro/alto: la sorgente è ondulata a mano libera, l'SVG più dritta e con una piega a metà (scarto 3-5 px, minore). Linea in alto leggermente inclinata nell'SVG, orizzontale-ondulata nella sorgente.
- Sagome grigie in basso (#BDBDBD): forma fedele; nel secondo gruppo l'SVG ha un'asta verticale (spigolo destro) che sporge di ~4 px oltre la sagoma e la tacca a «<» sul lato sinistro (minore).
- Colori OK. Nessun `<image>`.
**Verdetto: OK**

## p37 — Ciclo di confezione dello spacco vis a vis scostato (doppia pagina, 9 fasi)
Visti 4 riquadri (a vista).
- Scritte: presenti e uguali; refusi corretti: «Perro da stiro»→«Ferro da stiro», «orio»→«orlo», «ayovolare»→«agevolare» (nell'SVG: «agevolare» ✓), «Cucire le paramontura»→«Cucire la paramontura», «tagletti»→«taglietti». «cucitura» fase 7 (sorgente «cucttura/cutcura»): ok.
- Dubbio: titolo della pagina destra nella sorgente è illeggibile («VIS A VIS COSTATO» sovrapposto): l'SVG riporta «CICLO DI CONFEZIONE DELLO SPACCO VIS A VIS SCOSTATO» come a sinistra: lettura plausibile (log C).
- **Minore (layout):** nella pagina destra, fasi 6 e 9: l'ultima parola della riga («della», «paramontura e») tocca/oltrepassa di ~2-4 px il filo verticale della colonna (il corpo è più largo del serif); l'icona «Macchina lineare e forbici» nella cella 8 sfora di ~3 px.
- Schizzi 1-9: tutti presenti e nella posizione giusta; rette entro ~2-3 px a vista. Minore/maggiore: fase 5 e 8 più poveri (nella 8 il quadrato rosso a «X» è reso come quadrato rosa con triangolo; nella 5 il tratteggio rosso è più corto); fase 6: «U» in cima al disegno vs «tripla riga» nell'originale; fase 7: il tratto rosso «V» alla base assente. Pagina sinistra: l'ombra grigia a sinistra della sorgente (bordo pagina) non riprodotta: ok (bordo scansione).
- Colori OK (arancio #E07B30).
**Verdetto: OK** (minori)

## p38 — SC3 spacco sormontato (costruzione, mappa, sagome 1 e 2)
Visti 4 riquadri (a vista).
- Scritte: presenti e uguali; corretti «Entità dei segmento»→«del segmento», «A1.»→«A1,», «plegatura»→«piegatura», «placere»→«piacere» (nell'SVG il testo «a piacere» corretto; nota: la sorgente stampa «placere», refuso; nelle istruzioni dell'«Industrializzazione» l'SVG ha «a piacere»). Lettere B1 B B2 A A1 presenti; «Sagoma 1», «Sagoma 2» ok. «2.5 cm» come sorgente.
- Rette: mappa e sagome entro ~2-3 px a vista, ma il tratto verticale destro A/A1 del primo disegno nella sorgente è inclinato (A leggermente a destra in basso): nell'SVG è più verticale (scarto ~3-4 px, minore). Il tratto ondulato alto sulla sorgente è ondulato; nell'SVG ondulato anche in alto (ok).
- **Maggiore:** Sagoma 2 (in basso): nell'SVG la linea orizzontale alta della sagoma sinistra è staccata a sinistra (sporge fino a x≈920 come linea isolata, la sorgente ha il bordo alto continuo che unisce le due gambe e un doppio contorno); doppi contorni (linea interna parallela) della sorgente solo parziali nell'SVG; il triangolo dello spacco centrale nella gamba sinistra è dritto/spezzato diversamente (scarto ~5-8 px). Sagoma 1: punti scuri (due puntini neri in sorgente) assenti; tratteggio rosso interno diverso di ~3-6 px (minore).
- Colori OK; fondo crema pagina simile (#EDE8DE nel riquadro «Aspetto grafico»).
**Verdetto: OK** (minori) — con riserva sulla Sagoma 2 (bordo alto staccato): correggere se si vuole il controllo "millesimo".

## p39 — Ciclo di confezione dello spacco sormontato (due tabelle affiancate)
Visti 4 riquadri (a vista; il riquadro in basso a destra è vuoto in entrambe).
- Scritte: presenti e uguali; refusi corretti: «sttiare»→«stirare», «cutitura/cutltura»→«cucitura», «orio»→«orlo» (3 volte), «iorioa»→«forma» (lettura inferita: «che si forma fra la piegatura e l'orlo»: illeggibile in sorgente, da confermare), «dirito»→«diritto», «tagllacuce»→«tagliacuce», «sequendo»→«seguendo». Intestazione sinistra «CICLO DI CONFEZIONE SPACCO SORMONTATO», destra «…DELLO SPACCO SORMONTATO»: come sorgente.
- Schizzi: tutte le fasi (1-5, 4a, 4b) presenti; rette entro ~2-3 px a vista. **Maggiore/minore:** le cuciture a zig-zag rosse (sorgente: filo con onda fitta e doppia riga) sono rese con onda regolare e più rada; fase 1 (tabella destra): sagome con bordo sinistro ondulato fedele; la sorgente ha una piccola tacca/gancio in basso a sinistra e a destra, assenti nell'SVG; fasi 2-3: lo scalino (sormonto) ha forma a «Z» nella sorgente e nell'SVG un trattino obliquo staccato (scarto ~5-8 px). Fase 4a: lo schizzo ha l'angolo con riquadro rosso tratteggiato vs diagonale piena (minore).
- Colori OK (arancio #E67F2E; rosso mattone).
**Verdetto: OK** (minori)

## p41 — Tt1 tasca a toppa arricciata
Visti 4 riquadri (a vista).
- Scritte: presenti e uguali («Tt1 – TASCA A TOPPA ARRICCIATA», passi 1-6, «Tracciato», «Mappa della tasca arricciata», «Parte terminale della tasca ruotata», «Sagoma del listino e della tasca ruotata»). Nessun refuso. Serif→Figtree: minore. Nota: «Tt1» qui coincide con la sorgente.
- Rette/curve: rettangolo+listino, mappa con 4 settori, tasca ruotata (curva a ventaglio) e sagome azzurre (#B3D9F2): scarto a vista ≤2-3 px; angolo in basso a sinistra della mappa: l'SVG ha un doppio tratto (piccola «scheggia») che la sorgente non ha (minore).
- Schizzo «Aspetto grafico»: le pieghe a mano (7 tratti sinuosi con gancio in alto) sono rese con 7 tratti più regolari e ganci semplificati (minore, dichiarato).
- Parte terminale tasca ruotata: i tre pezzi a ventaglio in basso: il terzo in sorgente ha un bordo curvo/smusso, nell'SVG è un poligono (minore).
**Verdetto: OK**

## p42 — Cicli di confezione semiartigianale (tasca a toppa arricciata) + TI1 tasca a doppio filetto — SORGENTE GUASTA
Visti 4 riquadri (a vista).
- Scritte ricostruite (da far confermare; elenco già nel log C, verificato a vista): «Pused interfacing»→«Termoadesivo» (anche «elasticizzato»); «Siirare la cuctura for urn filato inferier…»→«Stirare la cucitura per un filato inferiore della tasca» (DUBBIO: il ciclo successivo dice «della parte inferiore della tasca», quindi la lettura plausibile è «filato inferiore» ma da verificare); «Sorfilllare un loto dei dee listini»→«Sorfilare un lato dei due listini»; «Applicare il manadeesatsaro un lato do»→«Applicare il termoadesivo su un lato del filetto» (DUBBIO); «cupo»→«sacco» (DUBBIO); «cuar di riaprire il cannonciho»→«cura di riaprire il cannoncino»; «Gieare verto l'allo»→«Girare verso l'alto»; «Cereare»→«Cercare»; «cuctture»→«cuciture», «presentanu»→«presentano», «Porbici»→«Forbici», «Ehtemere»→«Estendere» (DUBBIO), «sottostione»→«sottostante», «bloocare»→«bloccare». «transiato»→«tracciato». Codice «TI1» lasciato (probabile «Tt1»/«Tl1»): confrontare con p41 dove la tasca è «Tt1»: **qui è plausibile «Tt2»** — da decidere. Misure come sorgente (1.5, 2,8, 0,7, 1.4, 8×18, 5×18, 20×18).
- **Bloccante (scritta non verificabile):** scritta blu verticale nel disegno 8: sorgente illeggibile («CENTRETO/TAGLIA…» capovolta), SVG «TAGLIA AL CENTRO» (inventata).
- **Maggiore (layout):** nell'SVG diverse righe sforano la colonna a destra: fase 1 «…e stirare.» (la fine «stirare.» oltre il filetto verticale), fase 6 «presen-/tano» sul filo, fase 8 «…il filetto» sul filo: il testo tocca/oltrepassa il bordo della cella di ~3-8 px.
- **Maggiore (schizzi):** icone ferro da stiro (fase 2, in SVG una piccola «lama» grigia al posto del ferro) e forbici (fase 6: forbici stilizzate a cerchi) non fedeli; fase 4 (sacco/filetto): linee di cucitura rosse presenti ma mancano le linee del bordo piegato e dei punti; fase 6: «farfalla» nera presente; fase 7 doppio bordo ok. La texture azzurra del disegno TI1 (sorgente a puntinato) è tinta unita: minore.
- Colori OK (arancio mattone #C35A32 per i cicli in alto, arancio #E07B30 per TI1: nella sorgente le fasce dei due cicli in alto sono ocra/arancio chiaro con sfumatura: minore).
**Verdetto: DA CORREGGERE** (testi ricostruiti, scritta «TAGLIA AL CENTRO», testi che sforano la colonna, icone)

## p44 — Ciclo di confezione tasca a doppio filetto (fasi 9-13)
Visti 4 riquadri (a vista).
- Scritte: tutte presenti e uguali (9-13, «paramontura», «fodera», «rovescio tessuto», «diritto tessuto», «Macchina lineare»). Refuso corretto «superlore»→«superiore». Nota: apostrofo dritto «l'altro» come in sorgente (SVG idem): ok. Serif→Figtree.
- Rette: tabelle ed edges entro ~2 px a vista.
- **Maggiore/minore (schizzi):** i bordi strappati/ondulati dei tessuti sono resi a onde regolari più ampie e più alte (sorgente irregolare, ~3-4 px di ampiezza; SVG ~8-10 px): scarto fino a 6-8 px. Fase 12-13: il disegno a destra nella colonna (bordo ondulato sul filo verticale) ok come posizione ma più regolare; nella fase 11 (riquadro a sinistra) il tessuto azzurro ha contorno blu scuro e filo rosso: ok.
- Colori: azzurri (#BDDFF3, #8FC4EA), crema (#F5EFE0) fedeli.
**Verdetto: OK** (minori: ondulazioni più regolari)

## p48 — Ciclo di confezione per la lavorazione in serie (polsini, operazioni 1-13) — SORGENTE GUASTA
Visti 4 riquadri (a vista).
- Scritte: presenti per tutte le 13 operazioni. Ricostruzioni dai testi guasti (da far confermare; già nel log C, riscontrate a vista): «sopravvela» (sorgente «sopravvesta/sopreveia»: DUBBIO, forse «sopravvela»), «udesivatrice/adesivattico»→«adesivatrice», «Adcelvare»→«Adesivare», «soprapoizini»→«sopra-polsini», «catfoilo rifflatoro»→«coltello rifilatore», «Slicare le punte»→**«Stirare le punte» (DUBBIO)**, «Parbici»→«Forbici», «Unnà rivoltapunte»→«Unità rivoltapunte», «Orlere»→«Orlare», «attchetta con loga»→«etichetta con logo», «Imponturare»→«Impunturare», «linsare»→«lineare», «nelle parte»→«nella parte», «dello listini»→«due listini». Nota a vista: nella cella dell'op. 4 la sorgente scrive «Tavolo con forre da stiro o macchina stira colletti»: l'SVG ha «Tavolo con ferro da stiro o macchina stira colletti» (✓ corretto).
- Maggiore: righe delle operazioni 7 e 9 e 11: nella sorgente «Applicare l'attchetta con loga a quella con taglia di carré del distro…» → SVG «Applicare l'etichetta con logo a quella con taglia di carré del dietro» (ok); cella op. 7: «nelle parte che diverrà l'interno» → «nella parte che diverrà l'interno».
- **Maggiore (schizzi):** schizzi molto semplificati: op. 1 (sopravvela e sovralistino): la sorgente ha doppio contorno e il pezzo piccolo con intaglio; op. 3: manca la fila di punti «macchina» (bande di trattini grigi/neri sul bordo) e le fermate a cuneo; op. 4-5: mancano le punte nere (angoli annerti nell'op. 4) e le doppie file di punti; op. 6 manca la freccia doppia piccola e il bordo rosso della vela; op. 9/10/11: i riquadri-dettaglio hanno disegni diversi (sorgente: pieghe con nastri e frecce; SVG: poche linee) → scarto di forma 10-30 px; op. 8: forma del pezzo diversa (sorgente: bordo destro ondulato e più alto).
- Colori OK (arancio #E07B30, pesca, rosso per le cuciture).
**Verdetto: DA CORREGGERE** (schizzi troppo semplificati/diversi nelle ops 3-11; testi ricostruiti con 1-2 letture dubbie)

## p49 — Ciclo di confezione in serie (operazioni 14-23: spacco maniche, riporto, allacciatura, asole, bottoni, taschino)
Visti 4 riquadri (a vista).
- Scritte: tutte le 10 operazioni presenti. Refusi corretti confermati a vista: «Oriare»→«Orlare», «riporte»→«riporto», «dsetro e sinietro»→«destro e sinistro», «Bieccare/Bloccare», «dell'allaccature dei»→«dell'allacciatura del» (nota: l'SVG scrive «del davanti destro»; la sorgente «dei davanti destro»: **scelta di correzione grammaticale, non refuso evidente**; segnalo), «Macchino»→«Macchina» («Macchino lineare» in op. 18), «é bottoni»→«i bottoni», «eucitures»→«cuciture», «taschine»→«taschino». «Piegare a stirare»→«Piegare e stirare» (op. 17): refuso corretto. «Ferro da stiro o macchina stira finte davanti» invariato.
- Colore: sfondo celle grigio-crema (#F5F5F0) come sorgente; fascia intestazione marrone-arancio #B5522C ok. La sorgente ha il bordo/ombra grigia della scansione (foto del foglio): l'SVG no (voluto, minore).
- **Maggiore (schizzi):** semplificazioni forti: op. 14 (spacco maniche con riquadro di dettaglio: la sorgente ha una manica con lembo ripiegato e un dettaglio con piega ad «L», nell'SVG un tratto spezzato); op. 15 (stoffa strappata a forma irregolare con riporto doppio: l'SVG ha un tracciato diverso, con i due rettangoli a bordo singolo, scarto 10-20 px); op. 16 (riquadro con freccia/forme: l'SVG ha un poligono semplice, la sorgente una piega con nastro); op. 17: i due davanti sono presenti con contorni ok (scarto 3-6 px), i due dettagli in basso semplificati; op. 18: riquadro di dettaglio diverso; op. 21: bottoni: in sorgente il bottone ha fori «a croce piena», l'SVG un cerchio con 4 punti (minore); op. 23: il ferro da stiro nel taschino è una «macchia» grigia invece di un'icona ferro con simbolo (maggiore, minore).
- Rette tabella: entro ~2 px a vista.
**Verdetto: DA CORREGGERE** (schizzi di dettaglio delle ops 14-18 non fedeli; icona ferro; 1 correzione grammaticale da confermare)

## p50 — Ciclo di confezione in serie (operazioni 24-35: camicia) — parte del testo guasta
Visti 4 riquadri (a vista).
- Scritte: tutte le 12 operazioni presenti. Ricostruzioni (leggibili a vista, alcune dubbie): «positione/applicario»→«posizione/da applicare» (DUBBIO la formulazione: sorgente «a applicario»), «Cuotre»→«Cucire», «srhettere»→«rifilare» (DUBBIO: lettura di una parola coperta da macchia), «dovanti/spille»→«davanti/spalle» (op. 26: «Unire le spalle dei davanti con quelle del dietro»: sorgente «dei davanti», l'SVG ok), «incaetto/incaztro»→«incastro» (sorgente "doppio incaetto/incaztro"), «al applica»→«si applica», «alltazima/ahiesiae»→«alta»/«di alta qualità» (sorgente illeggibile «alltazima qualità al»: SVG «alta qualità si»: ricostruzione), «ingiese»→«inglese», «ssegnire»→«eseguire», «macchine lineare»→«lineari», «Chudiere»→«Chiudere», «sapraliatino»→«sovralistino», «soprapostino»→«soprapolsino» (op. 33: sorgente «sopra-postino»: DUBBIO, potrebbe essere «sopra-posto»), «aul»→«sul».
- **Maggiore (disegni):** schizzi molto semplificati e diversi nel dettaglio: op. 25-27 (carré, pezze con bordi frastagliati e piccoli arricciati: l'SVG usa poligoni a spigolo); op. 29 (camicia: simile come impostazione, la manica ha forma triangolare/diversa e il bordo ondulato a sinistra è più regolare; manca il tratteggio sul polsino); op. 30-35: dettagli e riquadri (con piega/nastro e freccia) sostituiti da poligoni e una linea tratteggiata; op. 31-32: il disegno del sottolistino non ha le pieghe sovrapposte della sorgente; scarto di forma 15-30 px.
- Colori OK (rosso mattone #A6381B per i disegni, fascia #B5522C).
- Una voce: nella cella 28 l'SVG scrive «doppio incastro» (non «incaetto»), ricostruzione: nota per master.
**Verdetto: DA CORREGGERE** (schizzi molto semplificati; 3-4 letture dubbie)

## p51 — Ciclo di finissaggio (operazioni 36-39)
Visti 4 riquadri (a vista; il taglio 2×2 cade a metà colonna «Schizzo», ho confrontato le due metà).
- Scritte: presenti e uguali: «Ciclo di finissaggio» (maiuscoletto), N. oper., Descrizione, Schizzo, Attrezzatura, 36-39, «Attaccabottoni» (corretto da «Attaccabbottoni»), «Tavolo di controllo. Forbici», «Ferro da stiro oppure apposita unità automatica», «Unità automatica per piegare / imbustare / inscatolare». «finissaggio» lasciato come termine tecnico (segnalare: forma corretta «finissaggio» o «finitura»).
- Tabella: rette entro ~2 px a vista; colori fascia (#C5552F) OK.
- **Maggiore (schizzi):** le camicie (op. 37, 38): nell'SVG il colletto è un «cappuccio» a V con forma diversa da quello a punte con montante della sorgente; le maniche e il polsino nella camicia 38 hanno forma diversa (manica più larga, bordo destro curvo; il polsino sinistro con il bottone è presente in entrambe ma di forma diversa); le camicie di 37 e 38 nell'SVG sono la stessa sagoma scalata (dichiarato nel log C), la sorgente ha una piega della manica (op. 37: manica ripiegata a nastro con curve; l'SVG ha una forma a «cuneo»). Ferro da stiro (op. 38): la sorgente ha un ferro con piastra e manico forato, l'SVG un blob grigio (scarto di forma). Op. 36 (polsino con bottoni): ok per posizione; spillo con filo rosso reso come arco rosso diverso dal nodo della sorgente (minore). Op. 39: scatola con camicia: nell'SVG il colletto è un triangolo con linea e il cartellino (non presente nella sorgente) e i bottoni sono 2 invece di 3 (minore/maggiore).
- Altro: la sorgente ha sfumatura bianco/crema ai bordi (carta): non riprodotta (minore).
**Verdetto: DA CORREGGERE** (camicie e icona ferro non fedeli; il testo è OK)
