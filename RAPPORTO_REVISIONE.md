# Storia V · Lez. 21 · Il mondo dal 2001 ad oggi · Parte 2 · v2

## Correzioni 28/12
**Difetto BLOCCANTE [P2 47:25–52:00]: verifica di sbarramento con risposte evidenziate nel video**
- Verificato: VERO. Sul 1080p di Vimeo (1253239209), da 47:28 a 50:28 del file originale, le 10 schede «Domanda N di 10» con l'opzione giusta in giallo e «giusta», mute.
- FATTO: tolto il tratto 2848,47–3030,30 s (181,83 s) dell'originale. Taglio su schede mute, tra la scheda Quiz che sfuma e il buio prima di «Fine della lezione»; nessuna voce toccata. Resta la scheda «Verifica di sbarramento · Quiz» (senza risposte) con la sosta VF a 2845,8 s (verificata con fotogramma), poi sigla finale con diritti, intro Compiti e i 4 compiti con la riga finale.
- Codifica: due pezzi copiati senza ricodificare (stream copy, concat). Durata 2948,3 s, 88450 fotogrammi, 1920×1080 30 fps, 314 MB.
- `controllo_rapido.py`: ESITO OK (LUFS −16,1, picco −1,8 dBTP, nessuna pausa mute oltre 2,5 s, nessuna fascia, nessuna schermata ferma oltre 3 min). Foglio e json in questa cartella. (Il «3/4 parole» del titolo riguarda la copertina, che sta in Parte 1.)

## Consegna
- Video a pezzi da 90 MB (`cat Storia_V_Lez21_Parte2_1080p_v2.mp4.part* > ...`), sha256 in `sha256_Parte2_v2.txt`.
- `soste_storia-V-lez21-p2.json`: Q4 924,85; Q5 1230,61; Q6 2143,64; Q7 2577,24; VF 2845,8 (invariati; solo VF riverificata con fotogramma).
- Durata nuova per la pagina: 2948,3 s (prima 3130,03).
- **`timeline_Parte2_v2.json` e `scheda_pubblicazione_Parte2_v2.json` sono RICOSTRUITE dalla pagina gh-pages (stops/tappe)**, perché il ramo revisione originale non esisteva: contengono argomenti 4–7, quiz e VF (tutti prima del taglio, invariati), non la timeline completa del montaggio.
- `compiti.json`: i 4 compiti da `compiti_lezioni.json` di gh-pages, uguali a quelli letti nel video.

## Non verificato
Tagli a metà frase, sincrono, voci Kore e pronuncia, timbro, correttezza delle domande, mappe ramo per ramo, sottotitoli, dispensa e PDF mappe: non toccati, fuori dal bloccante. Migliorie (A.md: intro «Compiti» senza pausa dedicata, schede quiz lunghe, slide di approfondimento) non fatte.
