# Controllo a 4× — seconda passata (controllore indipendente, non ha disegnato)

## Metodo e limiti (onesto)
- 30 SVG renderizzati con `rsvg.py ... 4` (6400 px di larghezza). Sorgente e SVG portati alla stessa larghezza (1800–2100 px) e confrontati **affiancati (sorgente sopra, SVG sotto)** in 3 fasce orizzontali × 3 colonne = **9 riquadri per pagina, 270 riquadri guardati con Read**, ingrandimento reale circa 1–3× la sorgente. Su p06 e p22 ho fatto in più zoom a ~4× sui punti dubbi.
- **Le misure «rette entro 1,5 px / curve entro 2 px» sono stime a vista, non certificate.** Indice numerico grezzo (nero <110, dilatazione 2 px alla scala sorgente): quota di tratti sorgente non coperti dall'SVG 4–58 % (mediana ~0,2). Con font diverso (Figtree al posto del serif) e tratti sfumati della sorgente è solo un indicatore. Valori più alti: p06 0,58, p38 0,55 (svg in più), p49 0,53, p31 0,48.
- Stima a vista: rette strutturali (tabelle, rettangoli, assi, tracciati) entro ~1,5–3 px; **curve di schizzi e sagome spesso oltre 2 px (fino a ~8–10 px)** — vale per quasi tutte le pagine e non è ripetuto ogni volta.
- Nessuna `<image>` (`grep -c "<image"` = 0 su tutti i 30). Nessun taglio di pagina. Colori originali (arancio/pesca, azzurro sagome, rosso tracciati) rispettati. Nessun testo che esce dalla colonna (verificato in tutte le pagine, incluse p31 PO2 e p42).
- Font: tutte le scritte sono in sans (Figtree) al posto del serif della sorgente; in p13 e p16–p17 alcune righe dello stesso paragrafo hanno font/corpo leggermente diversi. **Minore, generale, non ripetuto sotto.**
- Gravità: **bloccante** = scritta sbagliata/mancante, schizzo mancante o chiaramente di altra forma, testo fuori colonna; **minore** = resto. DUBBIO = scritta illeggibile in sorgente (ricostruita): non conta come difetto, va confermata dalla master.
- Pagine presenti: 30 (p03, 06–09, 12–18, 22, 25, 27–29, 31, 35–39, 41, 42, 44, 48–51).

## Riepilogo verdetti
| Tavola | Verdetto | Nota |
|---|---|---|
| p03 | OK | |
| p06 | **DA CORREGGERE** | scollo schizzo; riga AL2f |
| p07 | OK | |
| p08 | OK | minori (fasi 2–4 al limite) |
| p09 | OK | = p08 |
| p12 | OK | |
| p13 | OK | |
| p14 | OK | |
| p15 | OK | |
| p16 | OK | |
| p17 | OK | |
| p18 | OK | dubbi COs3; schizzo pizzo al limite |
| p22 | **DA CORREGGERE** | fase 7 e icona ferro |
| p25 | OK | |
| p27 | OK | |
| p28 | OK | |
| p29 | OK | dubbi |
| p31 | OK | dubbio PO2 |
| p35 | OK | dubbi |
| p36 | OK | minore: linea in più |
| p37 | OK | |
| p38 | OK | |
| p39 | OK | |
| p41 | OK | |
| p42 | OK | molti dubbi; sostituzione «Pused interfacing» |
| p44 | OK | |
| p48 | OK | |
| p49 | OK | |
| p50 | OK | dubbi |
| p51 | OK | minore: maniche/polsini angolari |

**OK: 28 · DA CORREGGERE: 2 (p06, p22).**

---
## Difetti per pagina

### p03 — OK
- Scritte tutte presenti e identiche; ultima riga ora «Tf1» (verificata anche da me sul riquadro: «Tf1»). Rette tabella entro ~1–2 px. Minore: font.

### p06 — DA CORREGGERE (3 bloccanti)
1. **BLOCCANTE** – «Aspetto grafico» AL2, schizzo del capo (alto sinistra): nella sorgente lo **scollo è a scodella concava** con le due spalle alte; nell'SVG il bordo superiore è una **gobba convessa** (altra forma). Bottoni: nella sorgente 4 asole con bottone grigio, nell'SVG 4 «0» vuoti. Minore: contorno sorgente grigio, SVG blu scuro; bordi ondulati attenuati; la linea centrale parte più in basso.
2. **BLOCCANTE** – riga grigia sotto **AL2f**: l'SVG riporta «Esogulhille con ɴiasuio serito diritto o» (gergo copiato dalla sorgente) mentre le righe gemelle AL2d e AL2e sono state ricostruite pulite («Eseguibile con tessuto uguale diritto e senza rovescio…»). Incoerente: o si ricostruisce anche AL2f (DUBBIO da confermare) o si lascia identica la sorgente ovunque. La seconda riga di AL2f ha «con tessuto double face» dove la sorgente ha «con losanto double face» (ricostruzione).
3. DUBBIO: righe grigie AL2d/e/f e «Per le varianti c, f» (sorgente «c. 1»).
- Refusi corretti: «Per la varianti»→«Per le varianti», «b. c. e. f»→«b, c, e, f».
- Fasi di ciclo e sagome: forme entro ~3–8 px; minore: passo 3, sorgente un solo segno doppio, SVG doppio filetto.

### p07 — OK
- Lettere E, A, O, B, C, E di AL4 **ora presenti**; AL3 idem. Testi identici salvo refusi («Contro»→«Centro», «Stirare le cuciture», ecc.).
- Minore: schizzi fasi AL3/AL4 più puliti e lineari di quelli a mano della sorgente (spessori, ondulazioni); forme e posizioni fedeli.

### p08 — OK (minori)
- Minore (al limite): schizzo AL5a/b a sinistra, bordo smerlato/ondulato reso come curva liscia; fasi 2–4: la sorgente ha bordo ondulato e piega arrotolata in basso, l'SVG ha contorni più lisci, e la fase 4 ha parte alta ad arco invece che scalloppata. Silhouette riconoscibile. Icona pressa-ferro semplificata. Mappa: lettere e linee presenti.

### p09 — OK (identica a p08, stesse note).

### p12 — OK
- Scritte identiche. Minore: schizzo colletto alla coreana, cerniera più semplice; curve sagome entro ~3–5 px.

### p13 — OK
- Curva G–A1 ora unica e liscia. Minore: curva del bordo inferiore «Sagoma della vela» a S un po' diversa (~6 px); font misti in due paragrafi.

### p14 — OK
- Minore: schizzo colletto più nitido (revers). Curve entro ~3–5 px.

### p15 — OK
- COc5a/b: collo con tratteggio, foglietto, bottone presenti. Minore: bordo inferiore ondulato reso quasi retto; curva interna della sagoma azzurra fino a ~10 px.

### p16 — OK
- Schizzo capo e sagome ora fedeli per forma. Refusi corretti: «Il»→«Il», «aderiece»→«aderisce», «une tacche»→«due tacche», «apporte»→«apportare». Minore: bozza del «particolare tecnico» con un piccolo rigonfiamento in alto a sinistra assente in sorgente; linea E2–E sostituisce quella E1.

### p17 — OK
- Giacca, tracciato, sagome con curva a S e tacca ora corrispondenti (entro ~3–8 px). Refusi: «Q»→«G», «Enea»→«linea», «conlerire»→«conferire». «G3» e «C4 e C3» DUBBIO.
- Minore: nella parte bassa della mappa la sorgente ha linee rosse piene, l'SVG tratteggiate; l'SVG ha un contorno nero sul lato sinistro che nella sorgente è solo rosso.

### p18 — OK (con DUBBI)
- **DUBBIO**: tutto il testo COs3 (passi 2, 3, 4, 10, 11, 13–18, didascalia «pretenda scollatura», «Il sopracolletto è la 68°», «punta sacca»): la sorgente è illeggibile, ricostruito. Nella riga 14–15 l'SVG ha uno spazio vuoto in più.
- Schizzo bolero in pizzo: la sorgente ha pizzo punteggiato; l'SVG usa un tratteggio a righe; forma complessiva e bordo smerlato simili. **Minore, al limite** del giudizio «schizzo semplificato».
- COs4 e tracciati entro ~3–6 px.

### p22 — DA CORREGGERE (1 bloccante)
1. **BLOCCANTE** – fase 7 «Stirare aprendo le cuciture»: nella sorgente il pezzo è **un unico corpo pieno** dal bordo sinistro alla punta destra, con la striscia inferiore separata; nell'SVG la parte centrale/destra tra lembo e striscia è **vuota (bianca)** con una spalla ricurva: struttura diversa. Il ferro da stiro in sorgente è pieno grigio con dettagli, nell'SVG solo contorno.
- Fasi 1–6, 8–9: forme riconoscibili ma curve oltre 2 px (fino ~10 px: la fase 1 ha il bordo superiore concavo in SVG, piatto in sorgente — minore).

### p25 — OK
- Scritte identiche; nella sorgente c'è una riga residua duplicata «e sottobraccio ampio.» (artefatto) **non riprodotta** nell'SVG: da elencare come refuso/artefatto eliminato. Curve entro ~3–6 px.

### p27 — OK
- Tacche presenti, contorni curvi. Minore: schizzo t-shirt, il collo in alto a destra non uguale (~5 px).

### p28 — OK
- Sagome azzurre ora curve; minore: sagoma sinistra MA3 con un lieve smusso in alto a sinistra assente in sorgente (~6 px). Refusi: «Snitlà»→«Entità», «cupola. i»→«cupola, i».

### p29 — OK (con DUBBI)
- DUBBIO: passi 3, 5, 6, 8 e tassello di MA4/MA5 (sorgente deformata). «S-S1 = 1.5-5 cm» come in sorgente. Sagome e tassello corrispondenti.

### p31 — OK (con DUBBIO)
- Titolo «POLSINIS EMPLICI» in sorgente → «POLSINI SEMPLICI» (refuso). PO2: testo ricostruito (DUBBIO), **ora dentro la colonna**. Minore: schizzi cuffie PO1b/c e PO2 più semplici (mancano alcuni tick di piega).

### p35 — OK (con DUBBI)
- DUBBIO: didascalia «Sopra, mappa e sagome spacco…»/«A destra, sagome tagliate…» e testo «Nelle sagome predisposte a ricevere lo spacco… doppio… anch'esso di 4 cm». Fasi 4a/b/c ora corrette per forma. Minore: tracciati superiori (mappa) un poco più nitidi.

### p36 — OK (minori)
- **Minore**: SVG ha una linea verticale in più lunga a destra della sagoma grande (x≈1372, ~340 px) che nella sorgente è solo un tick in alto e in basso; una delle due tacche a sinistra mancante.
- Refuso «Conglungere»→«Congiungere».

### p37 — OK (minori)
- Refusi: «Perro»→«Ferro», «cucttura», «ayovolare». Minore: fase 4 contorno in rosso pieno, sorgente nero con filo rosso interno; fase 6 con «U» in alto che in sorgente è un pettine; fase 8 rombo rosa pieno invece di piccola «X» a tratto. Spacco vis a vis scostato ora ok.

### p38 — OK
- Bordo alto di Sagoma 2 ora collegato. Minore: i bordi alti a ondulazione regolare invece che irregolare.

### p39 — OK
- Spacco sormontato ok; minore: zigzag più regolari.

### p41 — OK
- Minore: pieghe della tasca a linee rette dove la sorgente ha ricci a mano; «Parte terminale» angolo smussato un po' diverso (~5 px).

### p42 — OK (con DUBBI molti)
- **DUBBIO/sostituzione**: in sorgente «Pused interfacing» (inglese) → SVG «**Termoadesivo**»: è una traduzione, non una trascrizione; stessa cosa per «TI1»→«TI1» ok. DUBBI: passo 1 «Applicare il termoadesivo su un lato del filetto…» (sorgente «manadeesatsaro»); «TAGLIARE CENTRETO» (sorgente a specchio, non specchiata nell'SVG, «CENTRETO» conservato); molte altre righe delle due tabelle ricostruite.
- Testi ora **dentro le colonne**. Minore: icone ferro e forbici più semplici; striscia blu «Aspetto grafico» a puntini nella sorgente, piena nell'SVG.

### p44 — OK
- Minore: ondulazioni regolari invece che a mano.

### p48 — OK
- Schizzi ops 3–11 ora fedeli (forma, tratteggio, cerchi/riquadri). DUBBIO: «Stirare le punte» (sorgente «Slicare le punte»). Refusi: «Parbici»→«Forbici», «Unnà rivoltapontte»→«Unità rivoltapunte», «coilello»→«coltello». Minore: spessori.

### p49 — OK
- Ops 14–18 ora corrispondenti (forme e riquadri); icona ferro ok. «del davanti destro» (sorgente «dei»). Minore: op. 15 striscia in basso più semplice; op. 17 piegature a doppia linea semplificate.

### p50 — OK (con DUBBI)
- DUBBI: op. 24 («Segnare posizione taschino da applicare»), 25 («Cucire il doppio carré al dietro e rifilare il carré esterno»: «srhettere»→«rifilare» è una lettura), 28/29 («alta qualità si applica»: in op. 29 la sorgente suggerisce «altissima»), 33. Schizzi ora fedeli; minore: op. 27 spalle con bordo a ricci semplificato.

### p51 — OK
- Testi identici (refuso «Attaccabbottoni»→«Attaccabottoni»). **Minore (al limite)**: camicie di op. 36–38 con maniche/polsini più angolari della sorgente (che li ha arrotondati); posa e silhouette uguali. Ferro da stiro pieno, ok.

---
## Elenco totale
**Primo controllo:** 16 pagine DA CORREGGERE (p06, 07, 16, 17, 18, 22, 27, 28, 29, 31, 35, 42, 48, 49, 50, 51) e 14 OK con soli minori. Il primo controllo non numerava i singoli difetti: i bloccanti erano per lo più (a) schizzi infedeli/semplificati (p07 fasi, p16, p17, p18, p22, p27–29, p35, p48–51), (b) lettere mancanti (p07 AL4), (c) riga fuori colonna (p31), (d) testi ricostruiti/«TAGLIA AL CENTRO» e testo fuori colonna (p42, p29, p18, p06), (e) forbici/ferro (p22, p42, p49, p51).
- **Corretti** (verificati da me): **14 pagine su 16** — p07, p16, p17, p18, p27, p28, p29, p31, p35, p42, p48, p49, p50, p51 (lettere AL4 presenti, riga PO2 in colonna, testo p42 in colonna, «TAGLIA AL CENTRO» rimossa, schizzi fedeli per forma). Corretti anche p03 («Tf1»), p13 (curva G–A1), p15, p38 (bordo di Sagoma 2).
- **Residui bloccanti: 3 difetti su 2 pagine** — p06 (scollo schizzo; riga AL2f) e p22 (fase 7 + icona ferro).
- **Nuovi difetti trovati in questa passata** (non nel primo controllo): p06 scollo/AL2f, p36 linea verticale in più, p37 fase 4 colore, p42 «Termoadesivo» al posto di «Pused interfacing».
- **Residui minori** (non bloccanti, da accettare o da limare): curve oltre 2 px in quasi tutte le pagine (fino ~10 px sugli schizzi), bordi ondulati/ricci a mano resi più regolari (p08/p09, p15, p37–p39, p41, p44), ferro/forbici più semplici, font sans al posto del serif, p36 linea extra, p51 maniche angolari, p08/p09 fase 4 e p18 pizzo al limite.
- **Scritte DUBBIE da far confermare alla master** (sorgente illeggibile): p06 (AL2d/e/f), p17 («G3»/«C4 e C3»), p18 (COs3), p29 (MA4/MA5), p31 (PO2), p35, p42 (molte; «Termoadesivo», «TAGLIARE CENTRETO»), p48 («Stirare le punte»), p50 (op. 24, 25, 28, 29, 33).
- **Refusi sorgente corretti** (da elencare nel rapporto): vedi sezioni sopra (p06, p07, p16, p17, p28, p31, p36, p37, p48, p49, p51; p25 riga duplicata omessa).
- Non verificato: misure millimetriche certificate (solo stima a vista); il testo ricostruito non può essere confermato senza il PDF della prof.
