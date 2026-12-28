# RAPPORTO DI REVISIONE · Storia dell'arte V · Le Avanguardie a Parigi · Parte 1 (rifacimento con il modello approvato)

Tag `storia-arte-V-lez07`. Una sola Parte di 55.7 min (3339.6 s). Montaggio rifatto da zero con il modello approvato (grafica Letteratura V lez 19, schede blu scuro di Spagnolo). Riusati dalla consegna del 22-23/11 solo: trascrizione, tagli (rifatti qui sul video originale), quiz, verifica, compiti e le immagini delle opere da Wikimedia Commons.

## 1. Misure sul file finale

| Misura | Valore |
|---|---|
| File | `Storia_arte_Lez7_Parte1_1080p_v2.mp4` (in pezzi .parte_00..03 con sha256) |
| Formato | 1920x1080 30/1 |
| Durata | 3339.60 s = 55.66 min; fotogrammi attesi 100188 (= durata × 30) |
| Peso | 307 MB (limite 400) |
| Volume | -16.2 LUFS, picco -1.3 dBTP |
| Codifica | x264 veryfast, **CRF 22** (con CRF 19 il file pesava 505 MB: oltre il limite di 400; una sola codifica), AAC 192k 48 kHz |

Controllo rapido (`controllo_rapido.py`): vedi il json e il foglio dei fotogrammi nella consegna. Esito: **?**.

Scatto jingle dei Quiz (`controllo_jingle.py`, a +0,5 s dall'inizio della scheda):
```
Q1 atteso 538.567 trovato 538.572 scarto +0.005 OK
Q2 atteso 1077.167 trovato 1077.172 scarto +0.005 OK
Q3 atteso 1399.800 trovato 1399.805 scarto +0.005 OK
Q4 atteso 1800.867 trovato 1800.872 scarto +0.005 OK
Q5 atteso 2309.300 trovato 2309.305 scarto +0.005 OK
Q6 atteso 2574.633 trovato 2574.638 scarto +0.005 OK
Q7 atteso 3070.167 trovato 3070.172 scarto +0.005 OK
```

## 2. Struttura (timeline_Parte1.json, tempi del video finale)

Sigla 15 s → copertina con voce di benvenuto → introduzione del docente sulla copertina (D0, 1.7 min) → per ognuno dei 7 argomenti: titolo con jingle, docente 4:3 con fascia gialla e slide sincronizzate, approfondimento animato (voce Kore), pillola di ripasso (jingle repaso), quiz da 5 domande (jingle quiz a +0,5 s) → mappa del docente ramo per ramo dopo gli argomenti 2 (Fauves) e 5 (Cubismo) → glossario → ripasso finale → mappa finale → verifica di sbarramento (10 domande, soglia 80%) → sigla finale con avviso dei diritti e voce di chiusura → intro «Compiti» con jingle → compiti letti dalla voce Kore con le parole esatte del docente, uno alla volta con il bordo giallo. Tra ogni pezzo un ponte di 0,9 s con dissolvenza e `trans.wav`.

| Pezzo | Inizio (s) | Durata (s) |
|---|---|---|
| SIGLA | 0.0 | 15.0 |
| COVER | 15.9 | 28.6 |
| D0 | 45.4 | 99.2 |
| T1 | 145.5 | 3.4 |
| D1 | 149.8 | 307.6 |
| S1 | 458.3 | 41.3 |
| P1 | 500.6 | 36.6 |
| Q1 | 538.1 | 4.3 |
| T2 | 543.3 | 3.4 |
| D2 | 547.6 | 372.6 |
| S2 | 921.0 | 36.6 |
| MAP_FAUVES | 958.5 | 80.4 |
| P2 | 1039.8 | 36.0 |
| Q2 | 1076.7 | 4.3 |
| T3 | 1081.9 | 3.4 |
| D3 | 1086.2 | 237.9 |
| S3 | 1324.9 | 34.6 |
| P3 | 1360.4 | 38.0 |
| Q3 | 1399.3 | 4.3 |
| T4 | 1404.5 | 3.4 |
| D4 | 1408.8 | 321.6 |
| S4 | 1731.3 | 34.0 |
| P4 | 1766.2 | 33.3 |
| Q4 | 1800.4 | 4.3 |
| T5 | 1805.6 | 3.4 |
| D5 | 1809.9 | 340.2 |
| S5 | 2150.9 | 38.4 |
| MAP_CUBISMO | 2190.2 | 74.6 |
| P5 | 2265.8 | 42.1 |
| Q5 | 2308.8 | 4.3 |
| T6 | 2314.0 | 3.4 |
| D6 | 2318.3 | 185.1 |
| S6 | 2504.3 | 35.7 |
| P6 | 2540.9 | 32.3 |
| Q6 | 2574.1 | 4.3 |
| T7 | 2579.3 | 3.4 |
| D7 | 2583.6 | 408.3 |
| S7 | 2992.8 | 38.3 |
| P7 | 3032.0 | 36.7 |
| Q7 | 3069.7 | 4.3 |
| GL | 3074.9 | 44.1 |
| RF | 3119.8 | 40.2 |
| MAP_FINALE | 3160.9 | 78.9 |
| VE | 3240.8 | 4.3 |
| SIGLAF | 3246.0 | 5.0 |
| CI | 3251.9 | 3.6 |
| COMP | 3256.4 | 83.2 |

## 3. Tagli del docente (inizio/fine di ogni pezzo)

Ogni pezzo comincia e finisce su frase intera (controllo sulla trascrizione automatica). Le pause oltre 2,5 s sono accorciate a circa 1 s; i tagli cadono nelle pause con dissolvenze di 30 ms nel silenzio. Le ultime parole sono quelle della trascrizione automatica (può sbagliare i nomi).

| Pezzo | Inizio (min) | Fine (min) | Prime parole | Ultime 6-8 parole | Frase finita |
|---|---|---|---|---|---|
| D0 | 0.76 | 2.41 | Buongiorno e benvenuti. | mondiale compresa, si afferma la figura dell'artista d'avanguardia. | sì |
| D1 | 2.5 | 7.62 | Il termine deriva dal gergo militare. | volta, ma in questo caso in queste modalità. | sì |
| D2 | 9.13 | 15.34 | Matisse. | It key've doing it. | sì |
| D3 | 18.1 | 22.07 | Ora, parliamo in particolare e in | Non c'è prospettiva e se c'è è sfalsato. | sì |
| D4 | 23.48 | 28.84 | Ecco, sulla falsa riga di Matisse, | fortunata, anche se dipende dal punto di vista. | sì |
| D5 | 30.16 | 35.83 | Quindi ci sono diverse fasi. Allora, | debito quando cronologicamente entreremo in quegli argomenti, d'accordo? | sì |
| D6 | 38.64 | 41.72 | Allora. | addormentato il bacio. | sì |
| D7 | 43.06 | 49.87 | Ecco, usciamo. | panorama appunto della storia dell'arte del primo novecento. | sì |

Nota D2: la trascrizione automatica rende male l'ultima frase («It key've doing it»); le parole del docente sono «…Maurice de Vlaminck, André Derain.» (elenco che chiude la frase; non riascoltata parola per parola).


## 4. Voci Kore (generate dalla master)
Usate le voci già generate sul ramo `voci-storia-arte-V-lez07` (nessuna nuova richiesta di voci): INTRO, S1–S7 (per S7 la versione `S7_R2`), P1–P7, GL, RF (versione `RF_R2`), FIN, COMPITI, MAP_FAUVES, MAP_CUBISMO, MAP_FINALE. Le prime versioni RF e S7, con bordi troncati, non sono state usate. Ogni voce è stata trascritta e confrontata con il testo (somiglianza parola per parola, ASR automatico che sbaglia i nomi stranieri), bordi misurati sul file originale della voce (ampiezza nei primi e ultimi 50 ms, soglia 0,03). Nel montaggio ogni voce ha dissolvenza di 30 ms e volume portato a −16 LUFS.

| Voce | Parole | Somiglianza testo/ASR | Ampiezza primi 50 ms | Ampiezza ultimi 50 ms |
|---|---|---|---|---|
| INTRO | 55 | 0.889 | 0.0019 | 0.0097 |
| S1 | 87 | 0.96 | 0.0006 | 0.0011 |
| S2 | 75 | 0.831 | 0.0009 | 0.0005 |
| S3 | 73 | 0.918 | 0.0005 | 0.0009 |
| S4 | 69 | 0.899 | 0.0011 | 0.0256 |
| S5 | 79 | 0.897 | 0.0175 | 0.0005 |
| S6 | 69 | 0.934 | 0.0016 | 0.0006 |
| S7_R2 | 69 | 0.92 | 0.0043 | 0.0003 |
| P1 | 66 | 0.947 | 0.0026 | 0.0034 |
| P2 | 66 | 0.87 | 0.0034 | 0.001 |
| P3 | 70 | 0.894 | 0.0023 | 0.0007 |
| P4 | 58 | 0.914 | 0.0014 | 0.0006 |
| P5 | 70 | 0.841 | 0.0013 | 0.0006 |
| P6 | 54 | 0.917 | 0.001 | 0.0008 |
| P7 | 69 | 0.905 | 0.0015 | 0.0003 |
| GL | 79 | 0.906 | 0.0265 | 0.001 |
| RF_R2 | 79 | 0.881 | 0.0026 | 0.0004 |
| FIN | 6 | 1.0 | 0.0016 | 0.0005 |
| COMPITI | 179 | 0.922 | 0.0028 | 0.0014 |
| MAP_FAUVES | 147 | 0.877 | 0.0013 | 0.0012 |
| MAP_CUBISMO | 135 | 0.948 | 0.0016 | 0.0006 |
| MAP_FINALE | 104 | 0.874 | 0.0026 | 0.0005 |

Il nome del docente non compare in nessuna voce né in nessuna scheda animata (solo nella fascia gialla).

## 5. Refusi corretti e anomalie nel materiale del docente
Nelle nostre slide, schede e mappe (originali non toccati):
- «antiacademica» → «antiaccademica»; «fauvet» → «fauve»; apostrofi tipografici uniformati.
- Sullo schermo: «Scukin»/«Shuskin» (parlato) → **Shchukin**; «Brancusi» → **Brâncuși**; nomi stranieri scritti nella lingua originale (Salon d'Automne, Les Demoiselles d'Avignon, papiers découpés, Montparnasse…).
- Date/numeri: il docente dice «1918» per il ritratto di Jeanne Hébuterne, la sua slide riporta **1919**: sulla didascalia ho messo 1919 come la slide; **da segnalare a Sara**.
- La trascrizione automatica del parlato dà errori sui nomi (Brac, Shagal, FOV…): nei sottotitoli sono corretti con un dizionario dei nomi del materiale (vedi sotto).
- Le mappe del docente non hanno la domanda come titolo: scritti con le parole del docente, uguali alla voce: «Chi sono i Fauves?», «Che cos'è il Cubismo?», «Che cosa sono le Avanguardie?». Nel nodo «Espressionismo» la mappa del docente riporta «1905-25»; nella nostra mappa è «1905-1925» (cifre intere).
- La mappa finale del docente comprende Futurismo, Astrattismo, Dadaismo, Surrealismo, Metafisica (argomenti di altre lezioni): lasciata com'è, perché è la mappa del docente (la voce Kore la legge intera).
- Le mappe sono ridisegnate in vettoriale (HTML/SVG), una per ogni mappa del docente (Fauves, Cubismo, Avanguardie), con la sua struttura e le sue parole, colori BES con legenda in alto a destra, riquadri da 34 px, costruite ramo per ramo con il riquadro in giallo mentre la voce lo legge; la mappa intera resta ferma 4 s (con un suono di «mappa completa» per non avere pause mute). Nella mappa Fauves ho aggiunto i tre nodi separati Cézanne / Gauguin / Van Gogh come nell'originale del docente. Gli argomenti 1, 3, 4, 6 e 7 non hanno una mappa del docente: si chiudono con la pillola.
- I compiti sullo schermo sono le parole esatte del PDF del docente (confrontate col testo del PDF); la voce legge le stesse parole con i numeri in lettere.

## 6. Scelte che si discostano dalle regole (da sapere)
- **Approfondimenti animati**: 34–41 s invece di 40–60 s, perché le voci Kore già generate durano 31–38 s e non ho chiesto nuove voci (quota voci). Una sola immagine/cornice per approfondimento, solo con materiale del docente.
- **CRF 22** invece di 19 per stare sotto i 400 MB (con CRF 19: 505 MB).
- **Schede Quiz e Verifica da 4,3 s** (non 4,9 s) per non avere pause mute oltre 2,5 s: il jingle quiz è udibile fino a 1,6 s dal suo inizio (a +0,5 s).
- **Dispensa**: copertina solo con materia e titolo; le pagine sono le slide del docente nell'ordine di prima comparsa nel video (con la stessa numerazione «Pagina N» del video), con uno scatto fisso della webcam nel riquadro e la fascia gialla; compiti in fondo; testo invisibile selezionabile. Le schede blu animate (approfondimenti, pillole, glossario, riepiloghi) non sono nella dispensa. PDF delle mappe a parte, copertina con «MAPPE».
- Il riquadro del docente (4:3 con ombra grigia, correzione colore leggera) è ritagliato dalla sua webcam originale (185×139 px, ingrandita con Lanczos e nitidezza leggera): è più morbido di un riquadro nativo.
- Immagini dei docenti: le 12 opere dal PDF del docente sono ingrandite 3× con riduzione del rumore e nitidezza (risoluzione nativa 340–900 px sul lato lungo): **meno nitide di una scansione originale**. Non disponibili in alta risoluzione (protette o assenti su Commons): Picasso (Demoiselles, Gertrude Stein), Braque, Brâncuși, Archipenko, Matisse «Luxe, calme et volupté» (solo un dettaglio): usate quelle migliorate del docente; le opere solo nominate (Brâncuși, Archipenko, Testa di donna) non sono mostrate. Le altre (Danza, Felicità di vivere, Odalisca, Rousseau La guerra, Delaunay, Grand Palais, Petit Palais) sono da Wikimedia Commons a 1920 px.
- Sottotitoli: spenti all'avvio; docente = trascrizione automatica con dizionario dei nomi (Braque, Chagall, Matisse, Fauves, Signac, Kahnweiler, Apollinaire, Montmartre…), **non riletta parola per parola**; voci Kore = testo esatto; fatti sulla timeline del video finale.

## 7. Cosa NON è stato verificato
- Pronuncia dei nomi stranieri nelle voci Kore: **non ascoltata** (solo trascrizione automatica); ESITI.txt della master segnalava P2, P3, P5, MAP_FAUVES, MAP_FINALE «da controllare».
- Sincronia labbra/voce: per costruzione (audio e video presi dagli stessi fotogrammi dell'originale, scarto 0,00 s) e non con un misuratore sulle labbra; il video originale è una registrazione schermo di 30 fps.
- Le ultime parole di ogni pezzo sono quelle della trascrizione automatica (non riascoltate).
- Timbro della voce del docente (acuti sopra 4 kHz rispetto a sopra 100 Hz, misurato su tutti i pezzi del docente): **-16.2 dB sull'originale, -15.9 dB sul finale** (limite −9…−20: OK).
- Bordi dei tagli del docente: ultimi 0,1 s di ogni pezzo muti; due clic isolati nell'originale (fine D1) tolti.
- Controllo severo dell'intero video fotogramma per fotogramma: non fatto; vale il controllo rapido, il foglio dei fotogrammi e il controllo leggero dell'agente separato.


## Fonti delle immagini delle opere (Wikimedia Commons, da FONTI.md della master)
# Opere per storia-arte-V-lez07 (procurate dalla master, Wikimedia Commons, 1920 px sul lato lungo)

Copia nel rapporto la fonte di ogni opera che usi.

**Note:** Non disponibili (autori ancora protetti o file non trovato): Picasso (Demoiselles, Gertrude Stein), Braque, Brancusi, Archipenko, Matisse Luxe calme et volupté (su Commons solo un dettaglio). Per queste usa le immagini del prof migliorate e scrivilo nel rapporto.

| File | File su Commons | Licenza | Nota |
|---|---|---|---|
| 02_Matisse_La_danse_1910.jpg | [File:La Danse II, par Henri Matisse.jpg](https://commons.wikimedia.org/wiki/File:La_Danse_II,_par_Henri_Matisse.jpg) | Public domain |  |
| 03_Matisse_Bonheur_de_vivre_1906.jpg | [File:Le Bonheur de vivre Barnes (01c) - Flickr - rverc.jpg](https://commons.wikimedia.org/wiki/File:Le_Bonheur_de_vivre_Barnes_(01c)_-_Flickr_-_rverc.jpg) | Public domain |  |
| 04_Matisse_Studio_rosso_1911.jpg | [File:L'Atelier rouge, par Henri Matisse.jpg](https://commons.wikimedia.org/wiki/File:L%27Atelier_rouge,_par_Henri_Matisse.jpg) | Public domain |  |
| 05_Matisse_Odalisca_pantaloni_rossi_1921.jpg | [File:Odalisque à la culotte rouge d'Henri Matisse.jpg](https://commons.wikimedia.org/wiki/File:Odalisque_%C3%A0_la_culotte_rouge_d%27Henri_Matisse.jpg) | Public domain |  |
| 09_Rousseau_La_guerra_1894.jpg | [File:Henri Rousseau - La guerre.jpg](https://commons.wikimedia.org/wiki/File:Henri_Rousseau_-_La_guerre.jpg) | Public domain |  |
| 10_Delaunay_Finestre_1912.jpg | [File:Robert Delaunay, 1912, Les Fenêtres simultanée sur la ville (Simultaneous Windows on the City), 40 x 46 cm, Kunsthalle Hamburg.jpg](https://commons.wikimedia.org/wiki/File:Robert_Delaunay,_1912,_Les_Fen%C3%AAtres_simultan%C3%A9e_sur_la_ville_(Simultaneous_Windows_on_the_City),_40_x_46_cm,_Kunsthalle_Hamburg.jpg) | Public domain |  |
| 13_Grand_Palais_Parigi.jpg | [File:Facade of Grand Palais, Paris 9 November 2012 005.jpg](https://commons.wikimedia.org/wiki/File:Facade_of_Grand_Palais,_Paris_9_November_2012_005.jpg) | CC BY-SA 3.0 |  |
| 14_Petit_Palais_Parigi.jpg | [File:Petit Palais Paris 8e.jpg](https://commons.wikimedia.org/wiki/File:Petit_Palais_Paris_8e.jpg) | CC BY-SA 3.0 |  |

## 8. Controllo separato (agente leggero) e residui
Nessun difetto bloccante. Corretti dopo il controllo: refusi «Marc Chagall» e «Brâncuși» nel .vtt, titolo della scheda senza numero di lezione, dispensa ricompressa (JPEG, 10 MB, aspetto invariato). Residui non bloccanti:
- .vtt: restano alcune sovrapposizioni di pochi decimi di secondo tra blocchi (formato valido).
- Card ferma: a 24:21–26:40 e 47:32–49:51 la stessa card resta accesa circa 2 min (sotto i 3 min, sopra i 60 s).
- Fotogramma 40:35 (Chitarra di Picasso): aree scure nell'immagine, da verificare.
- Mappe: piccoli contatti tra riquadri in Fauves («per i colori impiegati puri…» / Van Gogh) e nella mappa finale (Fauves / «colori molto forti»); leggibili.
- Copertine di dispensa e mappe: solo materia e titolo (senza elenco argomenti).
- Dispensa: lo strato di testo invisibile può mostrare «Brâncu?i» (glifo ș) nelle pagine 25–29 e 38.
- Fonte-quiz: il controllo `controllo_finale.py` non ha potuto verificare i quiz (riferimenti non trovati); il jingle quiz è stato misurato con `controllo_jingle.py` (scarto +0,005 s).

## Correzioni 28/12

Video di riferimento: `Storia_arte_Lez7_Parte1_1080p_v2.mp4` (ricomposto dai pezzi, sha256 verificato, durata 3339,6 s). Nessuna ricodifica, nessun montaggio toccato.

1. **Durata Vimeo 3339,7 s ≠ pagina 3201,8 s (+138 s)** — VERIFICATO, vero ma non è un difetto del file. Il file `_v2` del ramo dura 3339,6 s, cioè quanto Vimeo: il video caricato su Vimeo è la `_v2`. La pagina (`CFG.dur` = 3201,77; soste Q1 531,5 … VF 3113,57) è ferma alla versione precedente. Non ho toccato la pagina. **Alla master:** aggiornare `CFG.dur` a 3339,6 e le soste con `soste_storia-arte-V-lez07-p1.json` (anche i `top` di ogni tappa vanno riallineati alla timeline v2).
2. **Soste fuori dalle schede** — VERIFICATO: i tempi della pagina sono quelli della versione vecchia; sul video `_v2` cadono su pillole/approfondimenti/mappe/slide perché il video è più lungo. Corretti in `soste_storia-arte-V-lez07-p1.json`: t = inizio scheda (da `timeline_Parte1_v2.json`) + 1,8 s:
   `{"Q1":539.9,"Q2":1078.5,"Q3":1401.1,"Q4":1802.2,"Q5":2310.6,"Q6":2575.9,"Q7":3071.5,"VF":3242.6}`
   Ogni tempo controllato estraendo il fotogramma dal video `_v2`: Q1…Q7 mostrano la scheda blu «Quiz N» con il titolo giusto dell'argomento (Il nuovo volto di Parigi; Matisse e i Fauves; L'evoluzione di Matisse; Picasso e Braque; Le fasi del Cubismo; Il Cubismo dei Salons, l'Orfismo e la scultura; Rousseau, Chagall e Modigliani); VF mostra «Verifica finale · Le Avanguardie a Parigi» (10 domande, 80%).
3. **QUIZ del Cubismo dei Salons a ≈42:54 con testo in dissolvenza** — NON è un difetto alla sosta: a 42:54 (2574,1 s) inizia la scheda, e a +1,8 s (2575,9 s, la sosta Q6) titolo e testi sono già pieni e leggibili (fotogramma controllato). Nessuna modifica.
4. Sigla finale con diritti: miglioria, non toccata.

Non verificato: voci, tagli, sincrono (fuori incarico). `controllo_rapido.py` non rilanciato: il video non è stato modificato (esito della v2 già nel ramo: `controllo_rapido_Storia_arte_Lez7_Parte1_1080p_v2.json`).
