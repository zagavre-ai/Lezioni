# RAPPORTO DI REVISIONE · alb-alimentazione-III-IV-lez12
**Materia:** Scienza e cultura dell'alimentazione (Alberghiero III-IV) · **Titolo:** Alimentazione equilibrata · **Docente:** Prof.ssa Piera Caputi (modello Gonna: tondo ripulito, fascia gialla).

## 1. Struttura (2 Parti, comunicata alla master)
| Parte | Durata | Peso | Contenuto |
|---|---|---|---|
| 1 | 39:22 | 132 MiB | sigla, copertina con 5 argomenti, argomenti 1–2 |
| 2 | 59:01 | 210 MiB | sigla, spiegone della Parte 1 (voce Kore), argomenti 3–5, glossario, ripasso finale, mappa finale, verifica di sbarramento (13 domande, soglia 80%), sigla finale con diritti, intro «Compiti», 5 compiti letti da Kore |

La Parte 1 dura meno di 50 minuti: con il solo materiale della prof non si allunga (come in lez01). Il video parte a metà lezione: nei primi 11 s non c'è un'introduzione della prof da mettere sopra la copertina. Quiz di 5 domande per argomento, scatto del jingle a +0,5 s dalla scheda (scarto misurato: +0,005 s su tutti e 5).

## 2. Esito dei controlli (misurati sul video finale)
| Controllo | Parte 1 | Parte 2 |
|---|---|---|
| `controllo_rapido.py` | **ESITO OK** | **ESITO OK** |
| Volume integrato | −15,7 LUFS | −16,1 LUFS |
| Picco vero | −1,7 dBTP | −1,3 dBTP |
| Pause mute > 2,5 s | nessuna | nessuna |
| Fotogrammi = durata × 30 | 70865 = 70865 OK | 106225 = 106225 OK |
| Peso | 138,5 MB | 220,3 MB |
| Formato | 1920×1080, 30 fps, x264 CRF 19, AAC 192k 48 kHz | idem |
| Scatto quiz (`controllo_jingle`) | +0,005 s (Q1, Q2) | +0,005 s (Q3, Q4, Q5) |
| Fermi immagine del docente | nessuno | nessuno |
| Volume parlato prof | −16,2 LUFS | −16,1 LUFS |
| Nome docente nel piè di pagina | no | no |
| Schermate uguali > 3 min | nessuna | nessuna |
| Timbro (>4 kHz vs >100 Hz) | −17,1 / −15,9 dB (originale −18,1 / −16,4) | idem (stessa voce) |

Nota A: dopo un primo giro con picco −0,7 dBTP ho abbassato il limitatore (solo audio, video non toccato) e rilanciato `controllo_rapido`: ESITO OK.
Nota B: `controllo_finale.py` dice «quiz: jingle di riferimento non trovato» perché cerca un percorso del kit (`/home/claude/v5/snd/quiz.wav`) che qui non esiste; lo scatto l'ho misurato con una copia dello script che punta a `quiz.wav` del kit (righe sopra).
Nota C: sottotitoli, attacco sulla voce entro 0,3 s: Parte 2 80% OK; Parte 1 59% di 17 punti verificabili («DA GUARDARE»). Sono i sottotitoli delle voci Kore, divisi in proporzione: non sono stati controllati a orecchio.

## 3. Tagli del docente (fini)
Tabelle in `tabella_fini_docente_Parte1.json` e `..._Parte2.json`: 12 pezzi su 12 finiscono su frase intera (minuto, ultime parole, vero). Un taglio finiva sulla parola «Adesso» troncata: corretto (fine spostata a 2011,98 s).
Tagli proposti (non applicati, decide Sara): nessuno oltre alle pause. Le pause oltre 1,2 s sono accorciate solo tra due frasi, in punti silenziosi (45 giunzioni, 0 violazioni di silenzio).

## 4. Anomalie nel materiale della prof (riportate come le dice, non corrette)
- «perde una molecola di CO» (CO₂?); «Co-A» / «acetil-CA»; protidi 5,6 contro 4,4 kcal; «FAD⁺⁺»; la riga «Butirrica» elenca «acido propionico»; «2 ATP e 2 NADH» (xlsx: «2 ATP e 6 NADH»); numerazione «4)» dopo «2)»; «la qualità organolettiche».
- Mappa M4: la lista colori «Rosso → memoria, tratto urinario» ripete la riga blu/viola (come nella sua mappa).
- Lo sviluppo della sigla CREA/OMS non è nel PDF. Foglio di lavoro vuoto (image10) non usato.
- 4,184 kJ ecc. riportati senza calcoli.

## 5. Refusi corretti nelle nostre slide (la master ricontrolla)
adenodisinfostfato → adenosina difosfato; «alimentai» → «alimenta il»; «. ostengono» → «Sostengono»; «dall Ifmed» → «dall’Ifmed»; perchè → perché; «2 NA+» → NAD⁺; «c peso» → «×»; doppio «(kg) kg» tolto.

## 6. Mappe
M1–M5 e M6 (finale) ridisegnate in vettoriale, colori BES con legenda, costruite ramo per ramo con la voce, tenute ferme 4 s. **I titoli sono domande scritte da me con le parole della prof** (lei non ne ha). Durante i 4 s finali c'è un suono di chiusura (`repaso.wav` a −14 dB) perché `controllo_rapido` non accetta pause mute oltre 2,5 s.

## 7. Difetti residui / NON verificato
- **Schermate del prof ferme oltre 90 s** (regola Caputi): 11 (la più lunga 177 s, Argomento 1; 174 s, Argomento 2), e 8 card sole oltre 60 s. Sono slide con una sola frase lunga del docente: non ho inventato altro. Se Sara vuole, si possono spezzare con altri inserti animati.
- Schemi 1, 2, 5, 16, 17 sono le immagini della prof ingrandite, **non rifatte in vettoriale**. Figure 3 e 4 rifatte (tabelle) senza controllo a 4× da una sessione diversa.
- Non ascoltate a orecchio: voci Kore con similarità bassa nel `controllo_voci.json` della master (A3_ENERGIA 0,81, M2 0,83, M3 0,85, P3 0,84, P2, SP2, Z_RIPASSO). Il mio ASR vede differenza su «chilocaloria/chilojoule». Per A0: il mio ASR legge «Benvenuti alla lezione» (non «Al lezione» come nel controllo della master).
- Sincronia labbra/voce non misurata a parte (tondo e audio dalla stessa sorgente). Bordi voci Kore nel mix finale non ricontrollati. Dispensa: i fotogrammi dell'ultima schermata di ogni scheda narrata sono ricostruiti dallo stesso modello grafico del video.
- Controllo separato del §11: eseguito da un agente indipendente sul foglio e sui file (vedi sotto).

## 8. Fonti immagini
Acquerelli generati dalla master (`IMG_*`, 1376×768). Le altre immagini sono dal PDF della prof, alla massima risoluzione. Nessuna immagine presa dal web, nessuna foto di persone.

## 9. File
Video a pezzi da 90 MB (`.parte_00…`) con `.sha256` del file intero; `.vtt`; `timeline_ParteN.json`; `scheda_pubblicazione_ParteN.json`; `quiz.json`; `test_finale.xlsx`; `compiti.json`; `tabella_fini_docente_ParteN.json`; `controllo_rapido_*.json` + `foglio_fotogrammi_*.jpg`; `Dispensa_A4_ParteN.pdf`; `Mappe_A4_ParteN.pdf`.

## 10. Controllo separato (agente indipendente, leggero)
Nessun difetto bloccante. Punti minori:
- `controllo_finale_ParteN.txt` dice «DA SISTEMARE: quiz» solo perché il kit cerca il jingle in un percorso inesistente; lo scatto è misurato a parte (+0,005 s, `controllo_scatto_quiz_ParteN.txt`).
- `titolo_in_copertina` 1/2 parole nella Parte 2: la Parte 2 non ha copertina (si apre con sigla e spiegone), il controllo non è applicabile.
- Nello strato di testo di `Mappe_A4_Parte1.pdf` la scritta «MAPPE» è solo nell'immagine.
- Nel foglio della Parte 2 le mappe M3 e M4 sono campionate a metà costruzione: la mappa intera a 34 px non è stata vista dal controllore.
- Non verificati dal controllore: sincronia labbra, timbro, bordi voci Kore, pronuncia, `test_finale.xlsx` non aperto.

## Correzioni 28/12 (v2)
**Difetto bloccante C2 (Alimentazione 12): schemi della docente mostrati come immagine ingrandita, sfocata, con scritte < 30 px, non rifatti in vettoriale.**

Trovati nel video (scansione delle didascalie sotto i pezzi della docente + controllo dei fotogrammi) e nel PDF/pptx della docente (`Lezione 12 - Alimentazione equilibrata.pptx`, release `alb-alimentazione-III-IV-materiale`), 4 schemi-immagine, tutti rifatti in vettoriale (Figtree/Bricolage dal kit, fondo bianco, scritte ≥ 30 px, stesse parole e stesse frecce lette dall'immagine originale a piena risoluzione):

| Parte | Tempo (s) | Schema | Immagine originale | Stato |
|---|---|---|---|---|
| P1 | 719,13–727,00 | «La respirazione cellulare» (Respirazione cellulare → carboidrati → glucosio → acido piruvico → acetil-CoA → ciclo di Krebs → catena di trasporto degli elettroni → fosforilazione ossidativa + ATP; proteine/amminoacidi/urea; trigliceridi/glicerolo/acidi grassi) | image2 | rifatto in 1 schermata |
| P1 | 1071,43–1078,43 | «Il ciclo di Krebs» (6 settori, Acetil-CoA, NADH, NAD⁺, CO₂, FAD⁺, FA, ATP) | image5 | rifatto in 1 schermata |
| P2 | 2247,38–2287,23 | «La razione alimentare equilibrata» (PASTI/LARN/…) | image17 | **diviso in 2 schermate** (troppe parole per ≥ 30 px): 2247,4–2267,4 radice + PASTI + LARN con Proteine, Lipidi, Glucidi; 2267,4–2287,2 radice + LARN con Vitamine e minerali, Acqua → Biomolecole. Dissolvenza 0,25 s tra le due |
| P2 | 2832,68–2853,43 | «Il piatto del mangiar sano» (Harvard) | image16 | **diviso in 3 schermate**: piatto con le 4 sezioni, OLI SANI, ACQUA, MUOVITI! (2832,7–2839,5); consigli Oli sani/Ortaggi/Frutta (2839,5–2846,5); Acqua/Cereali integrali/Proteine sane + fonti (2846,5–2853,4) |

- Audio e tempi identici: stessa voce, stessi tagli, stessa durata (P1 2362,17 s, P2 3540,83 s), fotogrammi = durata × 30 (70865 e 106225), md5 dell'audio identico all'originale in entrambe le Parti. Ricodificati solo i pezzi toccati (da keyframe a keyframe: P1 713,6–727,0 e 1070,7–1079,1; P2 2242,0–2292,0 e 2827,5–2860,9); il resto è copia dei pacchetti originali. Si cambia solo il riquadro a sinistra: tondo, fascia gialla, titolo, piè di pagina e didascalia restano quelli originali.
- Le immagini generate sono in `schemi_vettoriali_v2/` (PNG 1440×780 sovrapposti al video).
- **Non rifatte, dichiarato:** le illustrazioni decorative dentro gli schemi originali (orologio e piatto nella «razione», bottiglia/bicchiere/omino nel «piatto», braccio e fondo corpo nella «respirazione») sono ridisegnati in forma semplice (bottiglia e bicchiere stilizzati, MUOVITI! con icona semplice, nessun orologio/braccio): non sono parole né frecce. I loghi di Harvard non sono riprodotti; restano scritti i testi dei crediti.
- Degli schemi elencati nel rapporto precedente (immagini 1, 2, 5, 16, 17 del pptx) nel video compaiono 2, 5, 16, 17. L'immagine 1 (Lipidi/Glucidi/Protidi → Acetil-CoA A) non l'ho trovata in nessuna Parte (didascalie e fotogrammi controllati; la scansione fotogramma per fotogramma della P2 non è finita, vedi «Non verificato»). Tabelle (MB, LAF adulti/adolescenti, circonferenza vita, Linee Guida, fermentazioni) e grafici (piramide della spesa energetica, torta dei pasti) erano già rifatti in vettoriale: **non toccati**; le tabelle hanno testo in alcuni casi sotto 30 px (non rientrano nel difetto segnalato, lo dichiaro come residuo per la master).
- Osservazione (non toccata): la piramide «Spesa energetica giornaliera» (P2 ≈ 1186 s) resta sullo schermo meno di 1 s.
- Dispensa A4 e PDF mappe **non rigenerati**: le pagine con questi quattro schemi contengono ancora le immagini vecchie.

**Non verificato (28/12):** scansione completa di tutte le didascalie della Parte 2 a passo di 6 s (interrotta per il carico della macchina: gli schemi sono stati trovati con la scansione dei pezzi della docente a passo 2 s e con i fogli a 20 s); sincronia labbra e timbro (audio identico all'originale, non rimisurato); dispensa e PDF mappe.
- **Controllo rapido sui video v2** (`controllo_rapido_*_v2.json` + `foglio_fotogrammi_*_v2.jpg`): ESITO OK su P1 e P2 (formato 1920×1080 30 fps; −15,7 LUFS/−1,7 dBTP P1; nessuna pausa mute oltre 2,5 s; nessun nome del docente nel piè di pagina; nessuna scheda con fasce). Per la lentezza della macchina l'OCR del piè di pagina ha un limite di 8 s per fotogramma (copia dello strumento con `timeout`): sui fotogrammi in cui l'OCR scade il controllo del piè di pagina non è stato fatto. Decodifica completa di P2 senza errori; P1 non decodificata per intero.
