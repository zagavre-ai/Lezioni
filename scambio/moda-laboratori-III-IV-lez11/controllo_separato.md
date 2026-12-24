# Controllo separato · Laboratori, Giacche, Parte 1 (solo foglio + json, nessun video riscaricato)
1. Piè di pagina solo materia + «Pagina N»: OK. Su tutti i fotogrammi si legge «LABORATORI TECNOLOGICI ED ESERCITAZIONI» e «Pagina N»; json: nome_docente_nel_pie_di_pagina vuoto.
2. Schede titolo/quiz/ripasso/riepilogo blu scuro a tutto schermo: OK sui fotogrammi di quiz, ripasso e ripasso finale (nessuna fascia, nessuna scheda bianca); json: schede_con_fasce vuoto. Schede titolo (T1..T8, 5,2 s) e copertina NON VERIFICABILE: nessun fotogramma sul foglio.
3. Etichette sans, niente parentesi quadre: OK, caratteri sans; nessuna parentesi quadra visibile.
4. Docente nel tondo con fascia gialla «Prof.ssa Piera Caputi»: OK su tutte le slide con la prof.
5. Nessuna pausa muta oltre 2,5 s: OK (pause_mute = []).
6. Sigla finale poi intro Compiti: timeline coerente (SIGLAFIN 5,0 s, COMP_INTRO 3,5 s, COMP 65 s). Il foglio mostra «Compiti» su fondo scuro grigio-nero (non blu), forse in dissolvenza. L'avviso dei diritti della sigla NON VERIFICABILE (5 s, non sul foglio).
7. Card intere a 40 px: NON VERIFICABILE (misura px non nei file). Le card sembrano intere, max 3 per slide. Testo vicino al bordo o tagliato in basso in 3:24 («tailleur.»), 17:04 («all'ampiezza.»), 28:26 («parte del dietro.»), 32:59 («stessa.»): da controllare.
8. Nessuna schermata uguale oltre 3 min: OK per json (schermate_ferme_oltre_3_min vuoto). Oltre 90 s (Caputi): NON VERIFICABILE; il foglio campiona ogni ~2m17s e la timeline non ha i cambi slide. I pezzi D1..D8 durano 150–303 s, quindi serve il controllo.
9. Copertina con titolo «Giacche»: json dice «1/1 parole», scheda e compiti hanno il titolo «Giacche». La copertina non è sul foglio: NON VERIFICABILE a vista, OK da json.
10. Nessun numero di lezione: OK nei json e sui fotogrammi (il «Parte 1» nel titolo della scheda è la Parte, non la lezione). Copertina non vista.
11. Fondo bianco: OK sulle slide del foglio.
12. Quiz: OK. 8 quiz (Q1..Q8), 5 domande ciascuno, 1 giusta + 2 errate = 3 opzioni. I fotogrammi 12:31 e 42:06 corrispondono ai json.
13. Verifica 7 domande: OK (7 voci, 4 opzioni, indice giusto 0..3 valido). Soglia 80%: NON VERIFICABILE, non è scritta in nessun file. Con 7 domande l'80% è 5,6: servono 6 giuste.
14. Timeline: OK. T1..T8 e Q1..Q8 presenti in ordine, durata 3277,17 s = 54,62 min, uguale al json. Quiz da 44,0 s. 55 pezzi.
15. compiti.json: OK. Formato {titolo, esercizi:[{testo}]}, titolo «Giacche», 4 esercizi. Che siano le parole esatte della prof: NON VERIFICABILE.
16. Contenuto dei quiz: nessun errore evidente. Coerenti con le parole chiave e i ripassi sul foglio (v.v. 0 base, +2 classica, +1 Chanel; solino; plastron; GI1d; 168 cm; margini 1,2 / 1 cm).
    - Verifica D5: «Si riducono i volumi sui fianchi per inserire un fianchetto tecnico» non è nel ripasso, che dice solo «fianchetto tecnico nella zona ascellare». La parte sui volumi va controllata sulla trascrizione.
    - Verifica D3: corretta, DT = dietro, DF = diritto filo, coerente con la slide.
Audio e peso (dal json): −16,7 LUFS e −2,0 dBTP, OK; 337 MB sotto i 400; 1920x1080 30 fps; ESITO json OK.
Da correggere: nessun difetto bloccante. Da guardare: testo vicino al bordo delle card (punto 7), schermate ferme sopra 90 s (punto 8), fondo dell'intro Compiti (punto 6).
