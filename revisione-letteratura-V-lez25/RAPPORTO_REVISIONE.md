# CORREZIONE 06/12/2026 ore 00:55 (Italia) · Letteratura V · Lezione 25
**File nuovo:** `Letteratura_Lez25_Parte1_1080p.mp4` (a pezzi `.parte_00` e `.parte_01`, sha256 nel file `.sha256`: `cbd8fa46…05f2`, verificato sul file ricomposto), preparato il **06/12/2026 alle 00:55 ora italiana** (05/12 23:55 UTC). Partito dal file più nuovo del ramo (commit 881152c, 25/11 23:08). Ricodificati **solo i tratti toccati: 6475 fotogrammi su 71 354** (18 spezzoni, ognuno da un fotogramma chiave all'altro); il resto del video è copiato senza ricodifica, l'audio è copiato identico. Durata invariata: 2378,47 s = 71 354 fotogrammi; tempi di quiz, verifica, compiti, mappa: identici. **misurato** = con uno strumento; **non verificato** = non ho potuto.

## 1. Lampo bianco nelle transizioni (24) — FATTO
- **Causa:** a ogni cambio di scheda la dissolvenza passava dal bianco pieno (12 fotogrammi: 6 verso il bianco, 1 bianco, 5 dal bianco).
- **Ora:** stessa durata della transizione (0,4 s, 12 fotogrammi), ma **dissolvenza diretta da una scheda all'altra**, senza passare dal bianco. L'audio non è toccato (jingle e `trans.wav` dove erano), quindi niente sfasamenti.
- **Misurato (luminosità di tutti i fotogrammi, prima e dopo):** nelle 24 finestre il massimo era 255 (bianco pieno), ora è **38** (blu scuro); **fuori dalle finestre il video è identico** (differenza media massima 0,20 su 255 per fotogramma, effetto della ricodifica).
- Controllato a occhio su 4 transizioni (6:19, 30:13, 38:27, 17:16): il testo di una scheda sfuma nell'altra, nessun bianco.
- Minuti dell'elenco della master → minuto nel file nuovo (le righe dopo 27:49 sono spostate di −21,0 s rispetto al commit 0426d8e perché il file più nuovo ha l'ordine Argomento 5/6 corretto); fotogrammi della finestra:

| Elenco master | Nel file nuovo | Fotogrammi (dissolvenza) |
|---|---|---|
| 6:19 | 6:18.83 | 11359–11371 |
| 6:51 | 6:51.20 | 12330–12342 |
| 6:55 | 6:54.80 | 12438–12450 |
| 10:12 | 10:12.60 | 18372–18384 |
| 10:38 | 10:38.17 | 19139–19151 |
| 10:42 | 10:41.77 | 19247–19259 |
| 16:14 | 16:13.97 | 29213–29225 |
| 16:41 | 16:41.07 | 30026–30038 |
| 17:12 | 17:12.27 | 30962–30974 |
| 17:16 | 17:15.87 | 31070–31082 |
| 22:30 | 22:29.90 | 40491–40503 |
| 23:43 | 23:42.87 | 42680–42692 |
| 24:18 | 24:17.83 | 43729–43741 |
| 24:21 | 24:21.43 | 43837–43849 |
| 29:09 | 28:48.43 | 51847–51859 |
| 29:58 | 29:37.27 | 53312–53324 |
| 30:31 | 30:10.23 | 54301–54313 |
| 30:34 | 30:13.83 | 54409–54421 |
| 33:58 | 33:58.33 | 61144–61156 |
| 34:27 | 34:27.47 | 62018–62030 |
| 37:19 | 37:19.03 | 67165–67177 |
| 38:21 | 38:21.23 | 69031–69043 |
| 38:28 | 38:27.83 | 69229–69241 |
| 38:38 | 38:38.47 | 69548–69560 |

- **Scheda di pubblicazione:** aggiunto `t_verifica` = **2307,833 s** (38:27,8, inizio della scheda «Verifica finale»). Durata e tempi di Q1–Q6 invariati.

## Controllo rapido (misurato, `controllo_rapido.py`, foglio guardato)
−16,7 LUFS; picco −2,0 dBTP; 1920×1080 30 fps; 150,8 MB (sotto i 400); nessun nome del docente nel piè di pagina; titolo in copertina 3/3. **Unico errore del programma, già presente prima: scheda «Compiti» muta 60,7 s a 38:37.** Esito: DA CORREGGERE solo per quello (vedi «Visti ma non toccati»).

## Visti ma non toccati (NON corretti, come da istruzioni)
- **Compiti muti a 38:37 (60,7 s).** Nel file più vecchio del ramo voci c'è un messaggio del 26/11 01:04 che dice «COMPITI.wav pronta, inseriscila»; il messaggio di oggi dice di ignorare le richieste vecchie, quindi **non l'ho inserita**. Se serve, va richiesta.
- **Altre dissolvenze dal bianco, non nell'elenco della master (stesso difetto, 3 fotogrammi bianchi, accanto ai pezzi del docente):** 1:13,9; 1:16,7; 5:04,8; 6:57,6; 8:56,2; 10:44,6; 15:10,8; 17:18,7; 21:18,9; 24:24,2; 27:28,6; 30:16,6; 32:42,8; 36:23,7. **E ai confini della sigla finale:** 38:30,7; 38:35,7.
- **Sigla iniziale / introduzione (0:17–0:51):** fondo bianco per 34 s per scelta del modello; e la mappa (34:31–36:23) è su fondo bianco: è la pagina della mappa, non un lampo.
- **Mappa intera a 35:30:** nel foglio le scritte dei riquadri sembrano più piccole di 34 px (non misurato in questo giro).
- **Schede del docente bianche** (slide con il riquadro): fondo bianco da modello; le schede di titolo, ripasso e riepilogo sono già blu.

## Non verificato
- Ascolto umano (le transizioni cambiano solo il video; l'audio è copiato).
- Il controllo dell'agente separato del §11 non c'è stato; ho controllato io con il foglio dei fotogrammi e il json.

---

