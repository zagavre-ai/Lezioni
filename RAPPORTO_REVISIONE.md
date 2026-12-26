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
