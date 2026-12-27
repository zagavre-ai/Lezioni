# RAPPORTO REVISIONE · lezione 8 «Modellistica base» (Laboratori tecnologici, Tecnico Sistema Moda)

Tag: `moda-laboratori-III-IV-lez08` · due Parti, taglio alla fine dell'argomento 2 (approvato dalla master).

## Consegna
| | Parte 1 | Parte 2 |
|---|---|---|
| Contenuto | sigla, copertina, introduzione, argomenti 1 e 2 (titolo, prof, approfondimento, mappa, pillola, quiz) | sigla, **spiegone**, argomenti 3 e 4, glossario, ripasso finale, mappa finale, verifica, sigla finale con diritti, intro «Compiti», compiti |
| Durata | 48,39 min (2903,2 s) | 43,22 min (2593,2 s) |
| Formato | 1920×1080, 30 fps, x264 veryfast CRF 19, AAC 192k 48 kHz | idem |
| Peso | 188 MB | 220 MB |
| Volume (audio della prof e delle voci identico alla consegna del 22/12, solo rimesso nel nuovo video senza ricodificarlo) | −16,7 LUFS, picco −5,8 dBTP | −15,7 LUFS, picco −1,1 dBTP |
| `controllo_rapido.py` | **ESITO OK** | **ESITO OK** |
| Scatto jingle quiz | Q1 +0,002 s · Q2 +0,002 s | Q3 0,000 s · Q4 0,000 s |

File: video a pezzi da 90 MB con sha256 (`video/`: si riuniscono con `cat Laboratori_Lez8_ParteN_1080p.mp4.part* > …mp4`), `.vtt`, `timeline_ParteN.json`, `scheda_pubblicazione_ParteN.json`, `quiz_argomenti.json`, `verifica_sbarramento.json`, `compiti.json`, fogli dei fotogrammi e json del controllo rapido (guardati), `Dispensa_Parte1/2.pdf`, `Mappe_Modellistica_base.pdf`, `tabella_tagli.md`.

## Cosa è stato verificato (misurato)
- Controllo rapido: formato, peso, volume, nessuna pausa muta oltre 2,5 s, nessuna schermata identica oltre 3 minuti, nessun nome del docente nel piè di pagina, nessuna scheda con fasce, titolo in copertina 2/2 parole. Foglio dei fotogrammi aperto e guardato per entrambe le Parti.
- **Tagli del docente**: tabella in `tabella_tagli.md` (minuto, prime e ultime parole di ogni pezzo, frase finita sì/no). Il taglio cade 0,35 s dopo l'ultima parola; margine dalla frase seguente 0,10–0,52 s (il più stretto è il taglio prima dell'approfondimento 2: 0,10 s).
- **Pause**: 125 pause oltre 1,2 s accorciate a 0,6 s, solo tra frasi. Nessun'altra parola tolta.
- **Timbro** (acuti oltre 4 kHz rispetto a oltre 100 Hz, sullo stesso tratto di 60 s): finale da −10,8 a −13,8 dB; originale da −6,6 a −11,5 dB; scarto da −1,9 a −4,5 dB. Dentro il limite (−9…−20 dB). Catena audio: passa-alto 80 Hz, riduzione rumore leggera, normalizzazione, limitatore e taglio a 14 kHz prima dell'AAC (serviva per tenere il picco sotto −1 dBTP: la registrazione della prof ha scatti di rumore a piena scala, es. a 872 s della Parte 1).
- **Voci Kore** (21): trascritte e confrontate con i testi; le differenze sono solo cifre al posto delle lettere (l'ASR scrive «168 cm») e grafie dell'ASR («fettuccie», «culisse»). Bordi sotto 0,03 (controllo master, `controllo_voci.json`); dissolvenza 30–40 ms sul bordo finale. Voce e jingle dei quiz sono allineati.
- Sincronia: la durata dell'audio di ogni pezzo è stata confrontata con la linea del tempo (scarto massimo 0,07 s, sull'intro Compiti); trovato e corretto uno sfasamento di 1,4 s sull'audio delle schede Kore. **Il tondo della prof non è stato misurato con il metodo delle labbra a 0,04 s**: video e audio escono dalla stessa registrazione e sono tagliati insieme, ma lo scarto non è misurato.
- Quiz: 4 quiz da 5 domande (`quiz_argomenti.json`), verifica da 10 domande dal test Excel della prof (soglia 80%), compiti: 4 esercizi con le parole della prof.
- Dispensa A4 orizzontale: stesse slide e stessa grafica del video (una pagina per slide, stato finale), testo selezionabile; copertina con solo materia e titolo; piè di pagina materia e pagina. PDF mappe: copertina con «MAPPE», poi le 5 mappe.

## Cosa NON è stato verificato / difetti residui (da dire alla master)
1. **Quiz non ancora approvati** dalla master (20 domande, scritte solo con parole della prof).
2. **Cartamodelli, tabelle e schemi in vettoriale (rifatto il 27/12, decisione di Sara)**: vedi la sezione «Figure vettoriali» qui sotto. Residui dichiarati lì (illustrazioni a toni tracciate, foto dei capi e della modella tenute come foto migliorate, soglie non rispettate in alcune figure).
3. **Schermo fermo oltre 90 s (regola Caputi)**: alcune slide della prof restano uguali fino a 118 s tra un cambio di card e l'altro (la più lunga: la slide «Le linee di vestibilità», 118 s con due card). Il controllo rapido (3 minuti) è OK. Proposta: dividere quelle card.
4. **Durata delle Parti sotto i 50 minuti** (48,4 e 43,2): la lezione intera dura 91,6 min e si divide solo a fine argomento; non si allunga.
5. **Approfondimento 3** dura 29,6 s (testo Kore della master); gli altri 40–56 s.
6. **Nome della materia**: nella fascia gialla e nel piè di pagina uso «Laboratori tecnologici ed esercitazioni · Tecnico Sistema Moda». Fonti discordanti (PDF della prof: «Laboratori tecnologici – Tecnico Sistema Moda»; compiti: «Laboratori tecnologici ed esercitazioni libro 1 e 2»; avvio master: «…(Tecnico Istituto Moda)»). **Va confermato.**
7. **Pronuncia dei nomi stranieri** (coulisse, raglan, drop, TNT, Doryforos…): la voce non è stata ascoltata da me; solo trascritta.
8. **Sottotitoli**: fatti dalla trascrizione originale della prof riportata sulla linea del tempo del video finale (non con `sub_finale.py`: manca il modulo ASR del kit). Corretti «fettuccie→fettucce», «culisse→coulisse», tolti «Um/ehm» e i tratti in altri alfabeti dell'ASR. Non ricontrollati a orecchio.
9. **Pause tra pezzi e card**: tutti i cambi hanno `trans.wav` più dissolvenza 0,4 s. Le slide della prof cambiano card con la sua voce (allineamento automatico per radice delle parole, ±1 s, controllato a campione sul foglio, non sui 10 punti con la trascrizione).
10. **Immagini della prof**: nessuna foto di persone; le immagini del pptx sono ingrandite. Acquerelli (5) dalla master, ritagliati ai margini dell'immagine con 6% di margine, soggetto intero.
11. La dispensa ha una pagina per slide (stato finale), non una per ogni passaggio di card.
12. **Dispensa**: la dispensa consegnata il 22/12 aveva le pagine quasi vuote (il fotogramma era preso durante la dissolvenza finale della slide) e il numero di pagina sovrapposto due volte. Corretto in questa riconsegna (cattura a piena opacità, un solo «Pagina N»); ora le pagine mostrano le slide complete. Le pagine con figure sono ora 71 (Parte 1) e 65 (Parte 2) perché le figure con più immagini sono divise in slide consecutive.

## Figure vettoriali (riconsegna del 27/12: regola §8)
**Cosa è stato rifatto.** Tutti i cartamodelli, le tabelle e gli schemi della prof (21 figure in 23 componenti, cartella `figure_svg/`, un file SVG per scena) sono ora SVG: linee e rettangoli veri, **testo vero in Figtree**, scritte uguali all'originale, colori dell'originale (arancio #EF7D25, pesca #FDE7D5, griglia #5F5B58, verde #94C11E, testo #231F20), grandi (fino a 1330×840 px nella slide), mai tagliate. Le figure con più immagini sono divise in slide consecutive dentro la stessa finestra di tempo (stessi istanti di prima, stessa voce della prof). Rifatte solo le scene con le figure: Parte 1 (argomento 1 e 2, tre pezzi della prof) e Parte 2 (argomento 3, un pezzo). Le altre scene sono rimaste com'erano; ricodifica una sola volta.

**Come sono state disegnate (detto con onestà).** Non tutto a mano punto per punto: tabelle, griglie, parentesi, frecce, numerazioni e **tutte le scritte** sono costruite a mano come elementi vettoriali, con le coordinate agganciate alle linee dell'originale (misurate al decimo di pixel). I contorni dei capi, dei corpi e dei cartamodelli curvi sono **tracciati dall'immagine** (potrace, a strati di colore) e poi ripuliti (segni, puntini, macchie). Le illustrazioni a toni (maglie, kimono e drago, corpi) sono posterizzate a pochi toni: il contorno è fedele, le sfumature interne no.
**Foto tenute come foto (migliorate, non ridisegnate):** la modella della tavola antropometrica, le tre giacche, i sei colletti con le persone e la foto della modella nel 3: ingrandimento 4× di qualità, pulizia e nitidezza. Sono foto della prof, non schemi.

**Controllo al millesimo.** Eseguito da un agente separato (non ha disegnato le figure) con `figure_svg/verifica_vettoriale.py`: render a 4×, confronto dei bordi con l'originale ingrandito 4×, scritte confrontate una per una. Prima passata: 4 difetti bloccanti (tabella «Gradi» con righe spostate e due righe fuori vista; cinque scritte tagliate nella tavola antropometrica; blocchi di testo di s17_5 fuori dal riquadro di controllo e una linea in più; didascalie del kimono tagliate nel riquadro di controllo). Trovati e **corretti**: la tabella «Gradi» (geometria rifatta, ora p95 1,9 px a 4×, 95% dei bordi entro 2 px); la linea in più in s17_5 tolta; gli altri tre erano dovuti al riquadro di misura troppo stretto (le figure reali nel video sono intere: controllato sul render della slide), riquadri corretti. Aggiustamenti prima del controllo: allineamento di tutte le griglie alle linee reali (esattezza sub-pixel) e spessori delle linee.
**Misure finali (a 4×, bordi lunghi, scritte escluse):** tabelle prop_a, prop_b, stat, calib, vest34, indir, s22, s25, s30: p95 1,9–2,9 px, 90–99% dei bordi entro 2 px (rette entro 1,5 px: 86–93%). **Residui (soglie non rispettate al 100%):** tabelle vest, dirette, s15_4, vest2: 61–83% entro 2 px per lo spessore diverso delle linee, p95 2,9 px; strips_s16 (strisce): contorni entro 2 px ma spessori e sfumature diversi; s17_5 e s26_4: il confronto dei bordi è sporcato dalla zona ritoccata, dalla posterizzazione del kimono e dai testi aggiunti fuori dall'immagine originale; antrop: foto e griglia coincidono, il testo ha corpo 17 px contro 14 dell'originale (più leggibile). Non c'è garanzia di «millesimo» su tutte le curve.
**Non verificato:** confronto a 4× su tutta la figura per le illustrazioni grandi (guardato il contorno e i montaggi ridotti); differenza del carattere (l'originale ha un serif, il vettoriale usa Figtree come da regola); lettura di ogni cifra delle tabelle grandi fatta a occhio su ingrandimenti 3–7×.

**Dimensioni del testo.** Le tabelle grandi restano intere (mai spezzate), quindi il testo nelle slide è circa 22–26 px: **sotto i 28–30 px della regola**. Per farlo entrare servirebbe dividere le tabelle, che sarebbe spezzarle. Decide la master.

**Anomalie della prof RIPRODOTTE come sono (da portare a Sara):**
- numerazione dei pezzi nella figura del davanti/dietro: a sinistra «1 2 3 4 5 6 7 8 9 9 10» (11 caselle), a destra «1 3 4 5 6 7 8 9 10» (manca il 2);
- tabella della vestibilità (−2°…+2°) con il punto decimale (−0.1 cm, −0.05, +0.05, +0.1) mentre le altre tabelle usano la virgola;
- testo «Garamond Premier» e «Per il dietro:» ripetuto due volte nella figura dei pezzi a unità; il pezzo di destra aveva un bordo irregolare nell'originale: l'ho pulito;
- esempio 2 delle sezioni: «0,25» ripetuto per 15 colonne, poi «6 7 8 9 10»;
- ultima riga della tabella delle misure indirette «2/5 semicirconferenza seno» letta da un'immagine confusa;
- kimono con la parte alta tagliata già nella sua immagine; grafia «chimono» come nei suoi file;
- «Una unità antropometrica» e «Cinque unità» come scritto da lei.
Due barre arancioni decorative verticali della figura dei pezzi a unità non sono state riprodotte.

## Anomalie e refusi nel materiale della prof (da portare a Sara)
- Slide: doppi «;;» e «v.v..» (corretti nelle nostre slide: «v.v.» = grado di vestibilità, spiegato ogni volta).
- Parlato: percentuali taglie Italia dette con numeri confusi («settantuno uno per cento»): sullo schermo il testo del PDF (77,1% / 77,6%). Tratto del ginocchio: «un'unità antropometrica per 3–5 cm»: da controllare con la tabella del PDF. «livello ginocchio dell'inforcatura»: da controllare. Misure e numeri riportati come li dice lei.
- Grafia «chimono» come nei suoi file (la forma «kimono» è la più comune): lasciata com'è, da decidere.
- Le mappe della prof non hanno la domanda come titolo: scritta da me con le sue parole (costruite con le parole dei suoi compiti e delle sue slide; titolo della mappa finale composto da me).
- Espansioni aggiunte per il BES: «UA (unità antropometrica)», «TNT (tessuto non tessuto)», «v.v. (grado di vestibilità)».

## Tagli in più proposti (NON fatti; decide Sara)
- Intercalari «Um», «ehm», parole ripetute («l'antrop l'antropometria») e tratti dell'ASR sbagliato ai minuti 29:50 e 31:00 circa della sorgente.
- Le slide con una sola card oltre 90 s (vedi punto 3).
- Il minuto iniziale di presentazione (primi ~35 s) si può ridurre a un saluto.

## Tempi
Lezione di 75 minuti, due Parti: non chiude in 2 ore e mezza; la master è stata avvisata nello stato.

## Controllo dell'agente separato (sul foglio, sui json e sui PDF)
Giudizio: può essere consegnata. Difetti non bloccanti segnalati: tabelle piccole nelle pagine di sole immagini (Parte 1, 33:15 e 37:17); mappa finale Parte 1 (47:22) con testo dei rami in basso da misurare (≥34 px non misurato); tondo mosso a 45:21 (fotogramma nel gesto); scheda «Ripasso» a 24:18 della Parte 2 campionata all'inizio dell'animazione; card lunghe a 40 px o poco meno. Refuso «vissibilità/vesssibilità» nei sottotitoli: **corretto** nei `.vtt`. La verifica ha 6 opzioni per domanda (1 giusta + 5 sbagliate, come nel test Excel della prof): il player deve gestirle.
Non verificabile dal foglio (24 fotogrammi): schede di titolo, quiz, glossario, sigle.
