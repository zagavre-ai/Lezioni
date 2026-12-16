# Rapporto di revisione · Economia e marketing delle aziende della moda · «Marketing»
Tag `moda-economia-III-IV-lez03` · 16/12 · ricostruita da zero sul modello «Gonna» (prof nel tondo ripulito).

## Consegna
| Parte | Durata | Fotogrammi (=durata×30) | Peso | LUFS | Picco | Pause mute >2,5 s | Controllo rapido |
|---|---|---|---|---|---|---|---|
| 1 (sigla, copertina, argomenti 1–4) | 34:29 | 62079 ✔ | 114 MB | −16,2 | −1,6 dBTP | nessuna | **ESITO OK** |
| 2 (spiegone, argomenti 5–7, glossario, ripasso, mappa finale, verifica, compiti) | 41:52 | 75379 ✔ | 148 MB | −16,4 | −2,2 dBTP | nessuna | **ESITO OK** |

1920×1080, 30 fps, x264 veryfast CRF 19, AAC 192k 48 kHz. Video a pezzi da 90 MB con sha256. Foglio dei fotogrammi guardato (grafica bianca, tondo, fascia gialla, schede blu, mappe BES con legenda, piè di pagina solo materia e «Pagina N»).
Presenti: `.vtt`, `timeline_ParteN.json` (pezzi del docente chiamati `D1…D7`), `scheda_pubblicazione_ParteN.json`, `compiti.json` (5 domande della prof), `quiz_argomenti.json` (7×5, quelli di novembre), test Excel della prof, dispense A4 per Parte, PDF delle mappe.

## Decisione sulle Parti (da confermare alla master)
La lezione dura circa 76 min con il solo materiale suo: oltre i 65, quindi divisa a fine argomento (4 + 3). Le due Parti restano sotto i 50 min (34 e 42): non si allunga e non si inventa. Parte 2 si apre con lo spiegone Kore.

## Taglio dei pezzi della prof (tabella fine pezzo)
Tagli solo sulle pause: pause >1,2 s dopo frase finita → 0,6 s; >2,5 s non a fine frase → 1 s. Risparmio per argomento da 0,7 a 7 s. Nessuna proposta di altri tagli.
| Parte | Arg. | Minuto fine | Ultime parole | Frase finita |
|---|---|---|---|---|
| 1 | 1 | 8:06 | …prodotto di risposta alla domanda del consumatore ultimo. | sì |
| 1 | 2 | 17:28 | …sociale inerente alla sostenibilità e al benessere animale. | sì |
| 1 | 3 | 24:56 | …su quello che è il campo del mercato. | sì |
| 1 | 4 | 32:29 | …mettere in atto la mia strategia di concentrazione. | sì |
| 2 | 5 | 9:26 | …e quindi quello che è il marchio rinomato. | sì |
| 2 | 6 | 22:22 | …che la competitività presenta appunto nel mercato odierno. | sì |
| 2 | 7 | 33:54 | …il commercio, di quello che è il marketing. | sì |
Gli inizi coincidono con l'inizio del primo segmento trascritto di ogni argomento.

## Verificato
- Volume e picco, fotogrammi, peso, pause mute, schermate uguali, piè di pagina, schede senza fasce: `controllo_rapido.py` ESITO OK su entrambe le Parti.
- Timbro della prof (energia >4 kHz rispetto a >100 Hz): originale −9,3 dB; nel video finale da −9,5 a −11,2 dB (entro −9…−20). Catena: passa-alto 80 Hz, afftdn leggero, −4 dB prima del limitatore (l'originale superava lo 0 dB e andava in clipping).
- Scatto del jingle del quiz a +0,50 s in Q1–Q7 (scarto 0,0 s, misurato sui file audio delle schede).
- Schede muto: sulle mappe, sul ripasso finale e sui compiti un suono `trans.wav` leggero (−10 dB) rompe la pausa; la mappa intera resta ferma 4 s.
- Refusi corretti nelle nostre slide: accumunati→accomunati, kanecaron→kanekalon, Merrel→Merrell, Footlocker→Foot Locker.
- Sigle spiegate sullo schermo nelle «Parole chiave» (4P, 6W, CRM…).

## NON verificato (importante)
- **Non ho potuto ascoltare nulla.** Le voci Kore M4, M7, P3, P5 e COMPITI hanno somiglianza bassa nel `controllo_voci.json` (0,77–0,88); sembrano errori di trascrizione su cifre e sigle, ma **la master deve riascoltarle**.
- Sincronia labbra-voce (scarto 0,04 s): il tondo è tagliato dal video originale con gli stessi tempi dell'audio, ma non ho misurato lo scarto.
- Tempi delle frasi nelle voci narranti (accensione delle righe di ripasso, dei rami delle mappe, dei compiti): calcolati dalla trascrizione in proporzione ai caratteri; da controllare a campione.
- Bordo giallo delle card: i tempi sono messi a mano sulla trascrizione (153 card); non ho fatto il controllo a 10 punti con un agente separato. Il controllo rapido è stato fatto da me, non da un agente separato.
- Bordi delle voci (<0,03 negli ultimi 50 ms) e nomi stranieri pronunciati bene: non misurati. `controllo_jingle.py` e `controllo_finale.py` non lanciati (percorsi fissi del kit).
- I sottotitoli `.vtt` sono fatti dalla trascrizione della prof rimappata sui tagli, non con `sub_finale.py` (manca il suo modello): inizi dei blocchi approssimati di qualche decimo di secondo.
- Dispense: testo invisibile presente; le slide della prof sono riprese senza il tondo.
- Tondo: sorgente 852×480, tondo ≈62 px ingrandito ≈4,6×: leggermente morbido.

## Anomalie nel materiale della prof (riportate come le dice lei)
«Zalando.com», «Mariah in hijab», numeri di fatturato e quote di Desigual, Margiela, Armani, Prada (es. «Prada quota 24,8 %», «relativa 1,64») riportati senza calcoli.

## Scelte da ricontrollare
- Titoli-domanda delle mappe: M1, M4, M5, M6, M8 dai compiti della prof; **M2, M3, M7, M9, M10 scritti da me** con le sue parole.
- La prof non ha fatto una mappa unica: la mappa finale è fatta con i titoli dei 7 argomenti (mia).
- M7: il titolo «Marketing operativo» non è letto dalla voce.
- M9 collocata nell'argomento 7, ma contiene anche microambiente e quote di mercato dette nell'argomento 6.
- Nell'argomento 7 due card di chiusura (parole della prof, ripulite dai riempitivi) coprono 126 s senza card.
- Voci INTRO1/FIN1 di novembre non riusate (introduzione nuova `INTRO1_R2`).
- **Immagini mancanti**: IMG_vetrina e IMG_macroambiente (errore 503 lato master): nelle approfondimenti 6 e 7 la scheda è senza immagine. Gli altri acquerelli (copertina, confronto, boutique_borse, vintage) sono inseriti. Se arrivano, basta rifare le due schede.
