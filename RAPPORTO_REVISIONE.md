# RAPPORTO DI REVISIONE · Gonna · Parte 1 (argomenti 1-6)
Materia: Laboratori tecnologici ed esercitazioni · Lezione montata da zero nel modello Gonna · scadenza master 29/12.

## Misure sul video finale (controllo_rapido.py → ESITO OK)
1920×1080, 30 fps, 40,15 min, 131 MB (2 pezzi da 90 MB + sha256), −16,0 LUFS, picco −2,1 dBTP, nessuna pausa muta, nessuna schermata ferma oltre 3 min, nessun nome del docente nel piè di pagina. Quiz: scatto del jingle a +0,527 s dall'inizio della scheda (misurato, sempre uguale: scarto sistematico di 0,027 s rispetto a +0,5 s).
Timbro voce (energia >4 kHz meno >100 Hz): T1 −7,9; T2 −9,8; T3 −9,3; T4 −10,6; T5 −9,2; T6 −10,4 dB, **identico all'originale** (la pulizia non cambia il timbro). T1 è già −7,9 nell'originale della prof.
Tagli del docente: ogni pezzo comincia e finisce su frase intera (trascrizione); pause tra frasi oltre 1,2 s accorciate a 0,6 s.

| Pezzo | Minuto video | Inizio | Fine (ultime parole) | Frase finita |
|---|---|---|---|---|
| D1 | 0:34 → 14:39 | «In questa lezione andremo a trattare…» | «…dare fastidio alla figura che l'andrà ad indossare.» | sì |
| D2 | 17:30 → 21:37 | «Una variante di gonna è la…» | «…perché abbiamo detto che risulta essere più morbida.» | sì |
| D3 | 22:44 → 25:02 | «Un'altra variante della gonna…» | «…appunto di avere una linea molto più morbida.» | sì |
| D4 | 26:12 → 28:20 | «Per quanto riguarda invece una gonna…» | «…aggiungere il grado di vestibilità ed eventuali sormontoni.» | sì |
| D5 | 29:36 → 32:40 | «Per quanto riguarda invece la gonna…» | «…vita verrà aggiunta la visibilità e i sormontoni.» | sì |
| D6 | 33:48 → 37:26 | «Nella mini gonna portafoglio con baschina…» | «…che ci consentono di realizzare il nostro davanti.» | sì |

## Controllo separato (agente che non ha montato) – difetti trovati
Corretti: sottotitoli «l'sagome»→«le sagome», «paromontura»→«paramontura», «baschina simmetrica»→«baschina asimmetrica» (la trascrizione automatica aveva sentito «simmetrica»; il titolo della prof è «asimmetrica»: **la master controlli all'ascolto**, minuti 33:49 e 33:53).
Misure di `fig_tubo.py` (cartamodello base, taglia 42, UA=21 cm): tutte coerenti con il PDF (B=18, C=58, BD=23/24, F1=19,5, A1=1,5/1, riprese 3×12 e 2×10, E1=1).

## Difetti RESIDUI (dichiarati, non corretti)
1. Cartamodello vettoriale (solo T1, dietro e davanti): mancano le etichette G1 e G2; il fianco F1→D è rettilineo (la prof lo disegna curvo); la vita A1–F1 è dritta (la prof la disegna morbida); il dietro non è specchiato come il suo; mancano le sagome azzurre «Sagoma del dietro/davanti» e le didascalie sotto la figura; una «x» isolata in basso a sinistra nelle due figure; etichette dei punti circa 26 px (sotto i 30 richiesti). Il confronto a 4× con soglie 1,5/2 px non è stato fatto: le figure della prof sono raster piccoli.
2. **Argomenti 2-6: nessun cartamodello rifatto in vettoriale.** Restano le slide con testo e le figure della prof non ridisegnate (il PDF ha solo immagini a bassa risoluzione, 300-780 px).
3. Card: ancorate alla trascrizione circa il 48%, le altre interpolate sulla lunghezza del testo: il bordo giallo può scostarsi più di ±1 s. Slide del cartamodello con 5 card (costruzione a passi); card di 7 righe a 24:15 (elenco fasi del PDF); una card che finisce con «:» (4:10).
4. Il tondo della prof non compare nelle schede del cartamodello e nell'approfondimento (come nel modello).
5. Nessuna colonna «Parole chiave». Slide con la metà bassa vuota.
6. Singole slide più lunghe di 60 s: T1 76,8 s, T2 64,4 s, T5 67,7 s (la card sola massima è 51,5 s); sotto i 90 s richiesti per Caputi.
7. Voci Kore: trascritte dalla master (bordi 0,0), **non ascoltate da me**; pronuncia dei termini non verificata.
8. Non verificati: sincronia labbra/voce misurata, numero di pagine dispensa vs video (66 pagine, testo invisibile presente), PDF delle mappe (nessuna mappa), spiegone/sigla finale/verifica/compiti (nella Parte 2).

## Anomalie nel materiale della prof (riportate come le dice lei)
- p.23: «1,2 cm per piega» ma 5 cm / 8 pieghe = 0,625 (quiz Q5 domanda 5 riporta il dato della prof).
- PDF «vis a vis» scritto «vis-à-vis» nelle nostre grafiche; «DT» vs «DF» alle pp.14/18; il PDF firma «Prof.ssa Caputi Piera» con altra dicitura di materia (usata la scelta della master).
- Trascrizione: «vissibilità/visibilità» per «vestibilità», «esagome» per «sagome» corretti nei sottotitoli.
- Spiegazione Q4 domanda 3 poco aderente (risposta giusta), Q1 domanda 5 con risposta composta cerniera+fascioncino.

## Dispensa
`Dispensa_Laboratori_Lez3_Parte1_A4.pdf`: A4 orizzontale, 66 pagine, copertina con solo materia e titolo, testo invisibile.
