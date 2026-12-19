# RAPPORTO · Psicologia · «La percezione: la mente e la realtà» · Parte 1 (unica)
Chat di produzione `psicologia-I-II-lez03` · 19/12 · modello approvato (Psicologia lez. 11 come riferimento tecnico).

## 1. Misure sul video finale (misurato)
| Voce | Valore |
|---|---|
| File | `Psicologia_Lez03_Parte1_1080p.mp4`, 1920×1080, 30 fps, x264 veryfast CRF 21, AAC 192k 48 kHz |
| Durata | 49,53 min (2971,5 s) · una sola Parte (lezione sotto i 50 min con il solo materiale del prof: non allungata) |
| Peso | 293 MB (4 pezzi da 90 MB + `.sha256` del file intero) |
| Volume | −16,8 LUFS · picco −1,7 dBTP |
| Controllo rapido | **ESITO OK** (nessuna pausa muta > 2,5 s, nessun nome nel piè di pagina, nessuna scheda con fasce, nessuna schermata uguale > 3 min) |
| Scatto jingle quiz | 7 quiz su 7 a +0,003 s (`controllo_jingle.txt`) |
| Timbro voce (acuti > 4 kHz meno > 100 Hz) | originale −16,5 dB · finale −13,3 dB (campione sull'argomento 1): dentro −9…−20 |
| Pezzi del prof | 9, tutti dal file originale, stessi punti audio e video (nessuno scarto introdotto) |

## 2. Struttura (misurato dalla timeline)
Sigla di Psicologia (della master, 15 s) → copertina con voce di benvenuto → introduzione del prof sopra la copertina (0:55, sotto i 3 min) → 7 argomenti (titolo con jingle · prof con slide e card · approfondimento · pillola con jingle repaso · quiz 5 domande) → glossario → ripasso finale → ricapitolazione del prof → scheda verifica di sbarramento → sigla finale con avviso diritti.
Quiz: `quiz_argomenti.json` (7×5). Verifica: `verifica_finale.json` (10 domande dal test Excel del prof, soglia 80%).

## 3. Tagli del prof: fine di ogni pezzo
Vedi `tabella_tagli.md`. Tutti i pezzi finiscono su frase intera. D04 e D07/D08 sono tagliati a metà segmento sulla parola (la trascrizione li univa a un inizio a vuoto «e quindi la» e al principio della frase dopo). Card accese: controllo su 10 punti in `tabella_card.md` (±1 s).

## 4. Correzioni, refusi, anomalie
- Excel del prof: «Quale **studioe** è considerato…» corretto in «studioso» (refuso). Il resto delle domande riportato com'è.
- Il prof dice più volte «angoscia» dove intende **agnosia** (trascrizione): nei sottotitoli corretto solo dove il senso è certo («è invece l'agnosia», «come appunto l'agnosia»). Resta «angoscia perenne» (1890) e «Denso di angoscia» (1955), parole sue.
- Tema 4 (occhio) e indizi binoculari/monoculari, pregnanza: **non sono nel PDF**, sono detti dal prof a voce. Le card sono sue frasi riscritte pulite dalla trascrizione.
- Nomi sullo schermo scritti giusti (Gestalt, Wertheimer, Penrose, Rubin, von Senden, Ames, Müller-Lyer, Ponzo, Sacks). Nei testi delle voci Kore erano scritti in fonetica (Ghèstalt, Pènrous…) solo per la pronuncia; nei sottotitoli sono rimessi giusti.
- **Date e dati da confermare col prof:** nessun dato in contrasto tra PDF e voce. «Penrose 1958», «Gestalt 1912», «Ames 1946» riportati come dice il prof.

## 5. Cosa NON c'è / cosa NON è verificato (onestà)
- **Approfondimenti degli argomenti 2 e 4 mancano**: voci `AN2` e `AN4` richieste alla master (ramo `voci-…`) non ancora arrivate. Scene pronte nel progetto; basta rimontare. Gli altri argomenti hanno almeno un approfondimento (AN1, AN3, AN5, AN6+AN7, AN8).
- **Nessuna mappa del prof** (release `psicologia-I-II-materiale` non pubblicata): ogni argomento si chiude con la pillola di ripasso. Niente PDF mappe.
- **Nessun compito** (il prof non ne ha dati): niente intro «Compiti», niente `compiti.json`.
- Voci R1–R7 e FIN1 (vecchie, di novembre) non usate; nessuna lettura delle domande dei quiz.
- Quiz 1–7 scritti da me solo dal materiale del prof: **da approvare dalla master**.
- Sigla: quella della master (`scambio/mazzotti/sigle/Sigla_Psicologia_15s.mp4`).
- Immagini del prof (triangolo, vaso di Rubin, mela, 3 figure): estratte dal PDF a 386–942 px e ingrandite 3× con nitidezza. Sono piccole in origine; Wikimedia non raggiungibile da questa sessione (host non consentito), quindi nessuna versione più grande.
- Voci Kore vecchie (novembre): controllate dalla master allora (ESITI.txt tutti OK); io non le ho riascoltate né ritrascritte oggi.
- **Sincronismo labbra/voce non misurato con strumento** (scarto 0,04 s): audio e video del prof vengono dallo stesso file con gli stessi tagli. Verifica a vista non fatta su ogni pezzo.
- **Sottotitoli**: generati dalla trascrizione automatica con poche correzioni (nomi); **non riletti riga per riga**: restano errori di trascrizione (es. «la retina si di lato»).
- Dispensa A4: stesse slide del video, testo selezionabile; non confrontata pagina per pagina con il video.
- Codifica: ogni scena codificata una volta e poi il video finale ricodificato una volta (CRF 21) per stare sotto i 400 MB.
- Controllo severo del §11 da parte di un agente separato: vedi sezione 6.

## 6. Controllo dell'agente separato
Agente separato (solo foglio, json, tabelle, quiz, timeline, campione .vtt). Esito e mia risposta:
1. «Testo card troppo piccolo»: stima fatta sul foglio ridotto a 1/4. Le card sono impostate a 40 px (CSS) su 1080p; **non misurato sul video** con strumento.
2. «Taglio a metà frase» D04/D05/D07: la tabella `tabella_tagli.md` è stata rigenerata dopo i tagli sulla parola. D07 ora finisce su «Denso di angoscia.»; D04 su «…abbiate capito, d'accordo, ecco,» e D05 su «…dell'occhio, d'accordo» (frase completa, la trascrizione non mette il punto). Non riascoltati uno a uno: **da riascoltare dalla master**.
3. Compiti: nel materiale della release ci sono solo video, PDF ed Excel delle domande; nessun compito. **Da confermare dalla master.**
4. Verifica: nel video è la scheda di 3,9 s col jingle (come i quiz); il test a 10 domande è in `verifica_finale.json` per la pagina.
5. AN2 e AN4 mancano (voci non arrivate).
7. Card: i punti segnalati (24:38, 14:38) sono dentro ±1 s o campionati sul segmento sbagliato; non ricontrollati.
8. Sottotitoli: errori di trascrizione noti, non rivisti.
9. Quiz: risposta giusta spesso la più lunga e distrattori deboli in Q6/Q7: migliorie possibili. «Enrico Bellone» è nell'Excel del prof.
10–11. Pillole a 4–6 righe a fine voce (foglio ne mostra una parte). CRF 21 scelto per stare sotto i 400 MB nella prima prova; margine ora c'è (293 MB), non rifatto.

## 7. File consegnati
Video a pezzi + sha256 · `.vtt` · `timeline_Parte1.json` · `scheda_pubblicazione_Parte1.json` · `quiz_argomenti.json` · `verifica_finale.json` · `Psicologia_Lez03_dispensa.pdf` · `foglio_fotogrammi_*.jpg` · `controllo_rapido_*.json` · `controllo_jingle.txt` · `tabella_tagli.md` · `tabella_card.md`.
