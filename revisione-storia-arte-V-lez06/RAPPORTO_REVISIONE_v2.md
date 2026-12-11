# RAPPORTO DI REVISIONE · Storia dell'arte V · «Simbolismo e Art Nouveau» · Parte 1 (unica)
Rifacimento del 11/12 col modello approvato, con **tutte le 17 voci Kore vere** (ramo `voci-storia-arte-V-lez06`). Riusati dal giro del 22–23/11 solo: tagli del docente, testi delle schede, quiz, verifica, compiti, immagini delle opere della master (`opere-storia-arte-V`). Tutto il resto rifatto. Ramo di consegna: `revisione-storia-arte-V-lez06` (file nuovi con `_v2`; i file del 23/11 restano nel ramo e sono **superati**).

## 1. Misure sul file (`Storia_arte_V_Lez6_Parte1_1080p_v2.mp4`)
| Voce | Valore |
|---|---|
| Formato | 1920×1080, 30 fps, **58:25,5**, 105165 fotogrammi = 3505,5 s × 30 |
| Peso | **372 MiB** (389,5 MB), sotto 400 |
| Codifica | x264 veryfast, AAC 192k 48 kHz. **CRF 19 non basta per stare sotto 400 MB** su 58 minuti: pezzi (docente, schede, approfondimenti) a CRF 24, mappe a CRF 28; solo giunti e dissolvenze a CRF 19. Una sola codifica per pezzo, pezzi uniti senza ricodificare. **Scelta da confermare.** |
| Volume | −16,4 LUFS, picco −1,2 dB (tetto −1) |
| Timbro del docente (acuti >4 kHz meno volume >100 Hz) | originale / finale: D1 −16,3 / −16,1 dB · D3 −15,0 / −14,6 dB · D5 −16,1 / −15,9 dB (limiti −9/−20: OK). Filtro bassi 70 Hz, riduzione leggera del rumore, solo guadagno lineare |
| Scatto jingle quiz (`controllo_jingle.py`) | Q1–Q5: scarto +0,005 s (accettato ≤ 0,05) |
| Labbra/voce | scarto 0 per costruzione: webcam e audio dallo stesso istante dell'originale. **Non misurato con uno strumento separato** |
| `controllo_rapido.py` | arrivato in fondo. Nome del docente nel piè di pagina: nessuno · schede con fasce: nessuna · schermate uguali oltre 3 min: nessuna · titolo in copertina 3/3 parole · **ESITO «DA CORREGGERE» per una sola ragione: 2 pause mute oltre 2,5 s, 54:22 (4,3 s) e 56:27 (3,9 s), cioè la sosta di 4 s della mappa intera, prescritta dal §6, più la coda della voce.** Difetto non bloccante (§12). Se serve sonoro nella sosta, lo decide la master. Le pause delle schede quiz (prima 2,5 s) sono state accorciate (scheda 3,8 s) e ora non compaiono |
| Foglio dei fotogrammi | consegnato e **guardato** (24 fotogrammi) |

## 2. Struttura (CLAUDE.md §3)
Sigla *Storia dell'arte* 15 s (kit/sigle) → copertina con voce di benvenuto, senza riquadro → docente sulla copertina (2:02, max 3:00) → slide degli argomenti (qui il docente parla: riquadro presente; nessun riquadro sulla copertina animata) → 5 argomenti, ognuno: titolo con jingle, docente 4:3 (412×309 a x=1428, y=148) con fascia gialla, card intere ≤ 3 per slide a 40 px con bordo giallo all'inizio della frase, approfondimento animato (voce Kore 47–51 s), pillola con jingle `repaso`, quiz da 5 domande con scatto a +0,5 s → glossario (10 termini) → ripasso finale → **le 2 mappe del docente, costruite ramo per ramo con la voce** → verifica di sbarramento (10 domande dell'Excel del docente, soglia 80%) → sigla finale con avviso diritti → intro «Compiti» con jingle → compiti letti dalla voce `COMPITI`, uno alla volta con bordo giallo, riga finale a voce e a schermo. `trans.wav` più dissolvenza di 0,4 s a ogni cambio di pezzo. Una sola Parte (58:25 < 65): niente spiegone.
Piè di pagina: solo «STORIA DELL'ARTE V» e «Pagina N».

## 3. Timeline
| Pezzo | Inizio | Durata |
|---|---|---|
| SIGLA | 0:00 | 14.6 s |
| COVER | 0:14 | 29.2 s |
| INTRO1 | 0:43 | 121.9 s |
| INTRO2 | 2:45 | 131.4 s |
| T1 | 4:57 | 3.6 s |
| D1 | 5:00 | 303.5 s |
| A1 | 10:04 | 48.8 s |
| P1 | 10:52 | 24.8 s |
| Q1 | 11:17 | 3.8 s |
| T2 | 11:21 | 3.6 s |
| D2 | 11:25 | 489.0 s |
| A2 | 19:34 | 52.7 s |
| P2 | 20:26 | 29.4 s |
| Q2 | 20:56 | 3.8 s |
| T3 | 20:59 | 3.6 s |
| D3 | 21:03 | 581.5 s |
| A3 | 30:45 | 50.1 s |
| P3 | 31:35 | 27.5 s |
| Q3 | 32:02 | 3.8 s |
| T4 | 32:06 | 3.6 s |
| D4 | 32:10 | 511.2 s |
| A4 | 40:41 | 52.2 s |
| P4 | 41:33 | 29.1 s |
| Q4 | 42:02 | 3.8 s |
| T5 | 42:06 | 3.6 s |
| D5 | 42:10 | 330.5 s |
| A5 | 47:40 | 50.4 s |
| P5 | 48:30 | 28.7 s |
| Q5 | 48:59 | 3.8 s |
| GL | 49:03 | 87.6 s |
| RF | 50:31 | 57.6 s |
| M1 | 51:28 | 177.8 s |
| M2 | 54:26 | 124.8 s |
| VER | 56:31 | 12.2 s |
| SIGF | 56:43 | 4.6 s |
| CI | 56:48 | 3.1 s |
| CO | 56:51 | 94.3 s |

## 4. Tagli del docente: fine di ogni pezzo (sulla trascrizione automatica, nomi corretti nel testo qui sotto)
| Pezzo | Inizio nel video | Prime parole | Fine nel video | Fine (orig.) | Ultime 6-8 parole | Frase finita |
|---|---|---|---|---|---|---|
| INTRO1 | 0:43 | «Buongiorno e benvenuti alla lezione sul simbolismo.…» | 2:45 | 2:02 | «…simbolismo e l'Art Nouveau si sviluppano alla fine dell'ottocento.» | sì |
| INTRO2 | 2:45 | «come complesse risposte culturali ed artistiche. appunto.…» | 4:57 | 4:14 | «…sviluppo della psicanalisi, anche un po' di psicologico.» | sì |
| D1 | 5:00 | «In questo clima l'Art Nouveau altro filone…» | 10:04 | 9:17 | «…uso. Comune e anche alle architetture, anche all'esterno.» | sì |
| D2 | 11:25 | «Ecco, quindi vediamo che cosa accade in…» | 19:34 | 17:27 | «…la Art Nouveau a Vienna, cioè l'impero austro-ungarico.» | sì |
| D3 | 21:03 | «Sì, però qui le cose si fanno…» | 30:45 | 27:09 | «…viennese, e adesso ci spostiamo in Gran Bretagna.» | sì |
| D4 | 32:10 | «Anche qui c'è un'esperienza Art Nouveau, per…» | 40:41 | 35:40 | «…archi mattoni che sostengono la terrazza calpestabile. superior.» | sì |
| D5 | 42:10 | «E come appunto detto e annunciato, c'è…» | 47:40 | 41:12 | «…appunto l'Art Nouveau. Il liberty o il modernismo?» | sì |

Tagli messi nelle pause. Nessun pezzo accorciato nel contenuto; nessuna pausa originale oltre 2,5 s. D4 chiude con «…calpestabile superior[e]»: la trascrizione dà «superior» a sé, il taglio cade 0,45 s dopo la fine della parola, prima della ripresa a 2141,96 s dell'originale: **da ascoltare**. La trascrizione automatica sbaglia alcuni nomi («Ar Nouveau», «Climate Torna» per Klimt…): qui sopra corretti a mano solo nel testo del rapporto.

## 5. Voci Kore (tutte vere, 17)
Controllate: **bordi (ultimi/primi 50 ms) sotto 0,03 in tutte** (massimo 0,003); trascritte con `trascrivi.py` e confrontate parola per parola: nessuna parola mancante o cambiata salvo differenze del riconoscimento automatico (numeri in cifre invece che in lettere, «Hoffman», «Guarantee»…). Voci con la corrispondenza più bassa: V_VERIFICA 0,63 (solo numeri in lettere/cifre), M2_MAPPA 0,82 (nomi stranieri: Sezessionsstil, Kunstgewerbeschule, Guimard, Mackintosh), F_RIPASSO_FINALE 0,87, R4_RIPASSO 0,89, R2_RIPASSO 0,90. ESITI della master: R4 e F «DA CONTROLLARE», confrontate: nessuna parola diversa dal testo. **La pronuncia dei nomi stranieri e latini NON è stata ascoltata** da me (solo il riconoscimento automatico): la master controlli almeno M2_MAPPA, R4, F, COMPITI. Il nome del docente non compare in nessuna voce né scheda animata (solo nella fascia gialla).

## 6. Mappe (CLAUDE.md §6)
Le due mappe del docente ridisegnate in vettoriale (struttura, frecce, parole sue; titolo-domanda scritto da me: M1 «Che cos'è l'Art Nouveau?», M2 «Come si sviluppa l'Art Nouveau?»), colori BES con legenda, camera sul ramo in lettura (testo ≥ 34 px), riquadro in corso in giallo, mappa intera ferma 4 s. Le mappe sono generali, non per argomento: sono in fondo, prima della verifica, come deciso dalla master; gli argomenti chiudono con la pillola. **Nella mappa intera finale il testo scende sotto 34 px** (30–40 riquadri): è la sola eccezione ammessa (4 s). PDF a parte A4 con copertina «MAPPE».
Refusi corretti nelle mappe e nelle slide (elenco): Hotra→Horta, Gaudì→Gaudí, Kunstgeweberschule→Kunstgewerbeschule, Kunstler Osterreichs→Künstler Österreichs, Hoffman→Hoffmann, affiché→affinché, art nouveau→Art Nouveau; «Villa Igea»→Villa Igiea (anche nelle schede). «Sezessionstil» come scritto dal docente.

## 7. Numeri che non tornano (lasciati come li dice/scrive il docente: da portare a Sara)
Art Nouveau «1890-1910» (mappa 1) contro «1895 – primi del '900» (mappa 2); Palazzo della Secessione 1898 (slide e voce) contro 1897 (didascalia e mappa 2); Il bacio «1907» (mappe) contro «1907-08» (slide e voce); Palais Stoclet 1905 (mappa del docente); sulla quattordicesima esposizione della Secessione (Fregio di Beethoven) il docente dice «millenovecento…» e la trascrizione è incompleta: **la didascalia «1902» del Fregio è la data dell'opera dal file di Commons, non dal docente**.

## 8. Immagini (alta risoluzione)
- **Dalle slide del docente** (PDF, 340–790 px): ingrandite 4× con rete di super-risoluzione (EDSR) e rifilate (tolti i frammenti di didascalia stampata): Brasserie Bouillon Julien, pensilina Guimard (473×392 d'origine), Moreau, Casa Tassel, Palazzo della Secessione (547×364), Il bacio (709×709), Giuditta, Scuola d'arte di Glasgow, Sagrada Família, Casa Batlló, Casa Milà, Palazzina Fenoglio, Guaranty Building. Per la mappa: Toulouse-Lautrec, Mucha, Morris e Park Güell dal raster della mappa del docente (124–340 px d'origine, ingranditi 4× con EDSR: **ancora morbidi**: richiesta alla master se le vuole in alta risoluzione).
- **Dalla master (Wikimedia Commons, 1920 px), usate nelle schede mentre il docente ne parla:** Palais Stoclet, Villa Steiner, Fregio di Beethoven, Adele Bloch-Bauer I, Beardsley «Salomè», Palazzo Castiglioni, Villa Igiea, Segantini «Le due madri». Stoclet e Adele anche nella mappa 2. Fonti e licenze:

| File | File su Commons | Licenza | Nota |
|---|---|---|---|
| 01_Hoffmann_Palais_Stoclet_Bruxelles.jpg | [File:Bruxelles - Palais Stoclet (3) (cropped center).jpg](https://commons.wikimedia.org/wiki/File:Bruxelles_-_Palais_Stoclet_(3)_(cropped_center).jpg) | CC BY 2.0 |  |
| 02_Loos_Villa_Steiner_Vienna_1910.jpg | [File:Adolf Loos Haus Steiner mit Magnolie.jpg](https://commons.wikimedia.org/wiki/File:Adolf_Loos_Haus_Steiner_mit_Magnolie.jpg) | CC BY-SA 4.0 |  |
| 03_Klimt_Fregio_di_Beethoven_1902.jpg | [File:Klimt - Beethovenfries - Mittelwand.jpg](https://commons.wikimedia.org/wiki/File:Klimt_-_Beethovenfries_-_Mittelwand.jpg) | Public domain |  |
| 04_Klimt_Adele_Bloch-Bauer_I_1907.jpg | [File:Gustav Klimt, 1907, Adele Bloch-Bauer I, Neue Galerie New York.jpg](https://commons.wikimedia.org/wiki/File:Gustav_Klimt,_1907,_Adele_Bloch-Bauer_I,_Neue_Galerie_New_York.jpg) | Public domain |  |
| 06_Beardsley_Salome_1893.jpg | [File:Aubrey Beardsley's Illustrations to Salome by Oscar Wilde MET DP863674.jpg](https://commons.wikimedia.org/wiki/File:Aubrey_Beardsley%27s_Illustrations_to_Salome_by_Oscar_Wilde_MET_DP863674.jpg) | CC0 |  |
| 08_Sommaruga_Palazzo_Castiglioni_Milano.jpg | [File:9029 - Milano, C.so Venezia - Giuseppe Sommaruga, Pal. Castiglioni (1904) - Foto Giovanni Dall'Orto 22-Apr-2007.jpg](https://commons.wikimedia.org/wiki/File:9029_-_Milano,_C.so_Venezia_-_Giuseppe_Sommaruga,_Pal._Castiglioni_(1904)_-_Foto_Giovanni_Dall%27Orto_22-Apr-2007.jpg) | Attribution |  |
| 09_Basile_Villa_Igiea_esterno_lato_giardino.jpg | [File:Villa Igiea a Palermo lato giardino.jpg](https://commons.wikimedia.org/wiki/File:Villa_Igiea_a_Palermo_lato_giardino.jpg) | CC BY-SA 3.0 |  |
| 10_Galle_vaso.jpg | [File:Vase-Emile-Galle-vase-seulette-suis-1889-1900-1298.jpg](https://commons.wikimedia.org/wiki/File:Vase-Emile-Galle-vase-seulette-suis-1889-1900-1298.jpg) | CC BY-SA 3.0 |  |
| 11_Segantini_Le_due_madri_1889.jpg | [File:Giovanni segantini, le due madri, 1889.jpg](https://commons.wikimedia.org/wiki/File:Giovanni_segantini,_le_due_madri,_1889.jpg) | CC BY-SA 4.0 |  |

- **Non usata:** il vaso di Gallé (non è quello della slide). **Non reperite** (il docente le nomina): Casa del Popolo di Horta, biblioteca della Scuola d'arte di Glasgow, sala degli specchi di Villa Igiea.
- Nessuna foto di persone reali.

## 9. Altro
- **Webcam:** origine 245×137 px, ritaglio 4:3 183×137 px portato a 412×309 (2,25×) con riduzione leggera del rumore e nitidezza leggera; la testa tocca il bordo alto perché l'origine è così.
- **Quiz e verifica:** 25 domande scritte da me (giro del 22/11) solo dal materiale del docente, **da approvare dalla master**; verifica = 10 domande dell'Excel del docente (`verifica_finale.json`).
- **Compiti:** le 4 consegne del PDF «LEZIONE 6» del docente, parole esatte (`compiti.json`).
- **Dispensa** A4 orizzontale, 52 pagine, stesse slide del video senza riquadro, con strato di testo invisibile; **PDF delle mappe** A4: copertina con «MAPPE», materia e titolo, poi le 2 mappe. Né il nome del docente né il numero di lezione.
- **Sottotitoli** `.vtt` (887 cue, spenti all'avvio) sul video finale: parti del docente dalla trascrizione automatica con correzioni dei nomi, **non riletti uno per uno**; parti Kore dal testo della voce.
- `timeline_Parte1.json` e `scheda_pubblicazione_Parte1.json` rifatti sul video finale.

## 10. Cosa NON è stato verificato
- Ascolto delle voci Kore (pronuncia dei nomi stranieri) e del taglio D4.
- Sincronia labbra/voce con uno strumento separato; i 10 punti card/frase controllati a mano (tempi dalla trascrizione, ±1 s).
- Sottotitoli del docente: possibili errori del riconoscimento.
- Il video non è stato visto per intero: solo foglio dei fotogrammi, controlli automatici e fotogrammi a campione dei pezzi con le opere.
- Un controllo di un agente separato leggero (foglio, json, rapporto): vedi sotto.

## 11. Controllo separato (agente leggero su foglio, json, file)
Nessun difetto bloccante. Segnalati e **corretti**: «MAPPE» sovrapposto al titolo nel PDF delle mappe; numerazione delle pagine del PDF mappe. Restano: 2 pause mute della sosta di 4 s sulle mappe (vedi §1); testo della mappa intera finale sotto 34 px (4 s, eccezione del §6); numerazione «Pagina 1» sulle schede mappa **nel video** (non corretta, non bloccante). Non verificati dall'agente: audio, sottotitoli, sincronia, sha256.
