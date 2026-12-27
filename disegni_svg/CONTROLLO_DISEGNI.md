# CONTROLLO indipendente delle figure vettoriali (image6,7,8,11,12,13,14,15,17,18)

Controllore: sessione separata, non ha disegnato. Rapporti A/B/C ignorati, tutto rimisurato.

## Metodo (e suoi limiti)
- Render Chromium 4x (Figtree installato), originale ingrandito 4x cubica. Maschera di tratto (grigio<205 o saturo), scheletro (skimage), distanza bidirezionale scheletro→scheletro in **pixel a 4x**. Testo escluso con i bounding box dei `<text>` dell'SVG (dilatati 6 px a 4x).
- Soglie prescritte: rette 1,5 px, curve 2 px (a 4x). Classificazione retta/curva = linearità locale dello scheletro (raggio 40 px a 4x): euristica.
- **Limite importante**: nei fasci di linee parallele ravvicinate (image6, image8, in parte 14/15/18) a 4x le bande si fondono e lo scheletro è ambiguo; lì le cifre sovrastimano l'errore. Per questo ho guardato anche le sovrapposizioni (rosso=solo originale, blu=solo render, viola=comune) in /tmp/ck/ov*.png (copie ridotte s_ov*.png).
- Colori: solo confronto visivo + frazione di pixel con differenza>60 (5–11% per figura, include i glifi). Nessun campionamento puntuale dei colori per riquadro.
- Scritte: OCR tesseract ita+eng a 3x sull'originale confrontato con l'elenco dei `<text>`; poco affidabile su cifre piccole. Posizioni delle scritte entro 2 px **NON verificate** (solo confronto grossolano).
- Nessun `<image>`/raster in nessuno dei 10 SVG; viewBox=width/height=dimensioni dell'originale in tutti (verificato); nulla di tagliato nel render.

## Tabella riassuntiva
| Figura | Esito | p50 / p99 / max o→r (px4x) | p99 / max r→o | punti >2 px (o→r / r→o) | Difetto principale |
|---|---|---|---|---|---|
| image6 | DA CORREGGERE | 2.0 / 49.0 / 98.9 | 44.0 / 79.5 | 96581/219822 · 96280/219290 | Fasci di aliquote e spalla/giro manica non fedeli (vedi sotto); testi serif→Figtree con a capo diversi |
| image7 | DA CORREGGERE | 0.0 / 2.8 / 20.1 | 17.0 / 48.0 | 294/20522 · 1843/22483 | Spessore/colore di assi e linee diverso (blu in più ~(369,167),(167,104)); curva ~(700,127) e (413,57) >30 px4x |
| image8 | DA CORREGGERE | 2.0 / 11.3 / 22.5 | 9.0 / 21.4 | 17178/50163 · 21889/55733 | Bande aliasate approssimate: fasci non coincidenti fino a 22 px4x; linea verticale destra davanti ondulata |
| image11 | DA CORREGGERE | 1.0 / 3.0 / 16.1 | 14.0 / 62.4 | 369/17389 · 1337/18630 | Linea render in più a (167,255) 62 px4x; curve (352,397),(448,391) >20 px4x; spessore orig 5,7 vs render 4,0 |
| image12 | DA CORREGGERE | 0.0 / 4.0 / 43.0 | 5.0 / 22.2 | 373/19307 · 784/19917 | Retta originale non resa a (102,272) 43 px4x; curve (450,383) 22 px4x |
| image13 | DA CORREGGERE | 2.0 / 4.0 / 10.0 | 4.0 / 61.6 | 5592/30070 · 5650/30124 | Pannello 4: linee di costruzione renderizzate ~2x più spesse e più scure; curva sinistra ondulata/diversa; 18% punti >2 px |
| image14 | DA CORREGGERE | 0.0 / 6.4 / 18.0 | 8.2 / 16.3 | 1936/29967 · 2124/29727 | Curve di contorno e riprese a 16–18 px4x di scarto in più punti; spessore 6,0 orig vs 4,0 render |
| image15 | DA CORREGGERE | 0.0 / 5.8 / 32.5 | 7.0 / 16.5 | 1806/28935 · 2425/29165 | Retta mancante a (290,121) 32 px4x; curve fino a 16 px4x |
| image17 | DA CORREGGERE | 1.0 / 5.0 / 44.6 | 11.0 / 26.5 | 3353/40243 · 5944/42528 | Retta mancante nel render in zona tabella (512,72) 45 px4x; linee render in più a (316,660),(486,498) |
| image18 | DA CORREGGERE | 0.0 / 6.7 / 14.8 | 7.0 / 24.3 | 4313/38959 · 4825/39143 | Curve a ~(200,397),(503,464),(321,395) fino a 24 px4x; rette in più (256,467),(511,463) |

Nessuna figura rispetta rette 1,5 px / curve 2 px: l'esito OK non è assegnabile a nessuna (anche togliendo l'effetto fasci, p99 resta >2 px in tutte). Coordinate in px dell'originale (x4 per px a 4x).

## Dettaglio per figura

### image6 (2524×1696) — DA CORREGGERE
- Larghezza mediana tratto (px4x) orig/render: 24.0/28.0. Cluster fuori limite totali: 1877.
- Peggiori cluster (tipo, n punti scheletro, scarto max px4x, coordinate in px originale):
  - solo originale (manca/diverso nel render); curva; n=2192; max 98.9; (x=1055, y=96); baricentro (1091,80)
  - solo originale (manca/diverso nel render); curva; n=2556; max 95.3; (x=1688, y=47); baricentro (1684,62)
  - solo originale (manca/diverso nel render); curva; n=7346; max 88.3; (x=1952, y=503); baricentro (2028,378)
  - solo originale (manca/diverso nel render); retta; n=296; max 81.0; (x=1804, y=1279); baricentro (1800,1294)
  - solo render (in più/spostato); retta; n=4406; max 79.5; (x=1353, y=124); baricentro (1394,262)
  - solo render (in più/spostato); curva; n=9270; max 79.0; (x=578, y=116); baricentro (526,772)
  - solo render (in più/spostato); retta; n=3797; max 69.2; (x=841, y=283); baricentro (840,651)
  - solo originale (manca/diverso nel render); retta; n=11436; max 67.0; (x=564, y=774); baricentro (534,970)
- `<text>` nell'SVG: 79. Elenco: start | start | Garodo | P1. | Il | tracciato | si | muove | proporzionalmente | rispetto | alla | linea | dello | scollo | che | rimane | ferma. | È | il | metodo | più | usato. | Metodo | P2. | Il | tracciato | si | muove | proporzionalmente | rispetto | alla | linea | del | petto | o | delle | spalle, | che | rimane | ferma. | È | poco | usato. | Metodo | C. | Il | tracciato | si | muove | sulla | linea | del | centro, | mentre | il | fianco | rimane | fermo. | Metodo | F. | Il | tracciato | si | muove | sulla | linea | del | fianco, | mentre | il | centro | rimane | fermo. | start | start 

### image7 (836×454) — DA CORREGGERE
- Larghezza mediana tratto (px4x) orig/render: 4.0/4.0. Cluster fuori limite totali: 151.
- Peggiori cluster (tipo, n punti scheletro, scarto max px4x, coordinate in px originale):
  - solo render (in più/spostato); retta; n=181; max 48.0; (x=369, y=167); baricentro (373,161)
  - solo render (in più/spostato); retta; n=87; max 45.0; (x=167, y=104); baricentro (167,104)
  - solo render (in più/spostato); curva; n=71; max 35.0; (x=700, y=127); baricentro (700,126)
  - solo render (in più/spostato); curva; n=71; max 30.0; (x=413, y=57); baricentro (412,55)
  - solo render (in più/spostato); curva; n=93; max 26.3; (x=189, y=351); baricentro (194,351)
  - solo render (in più/spostato); retta; n=54; max 22.0; (x=200, y=72); baricentro (200,70)
  - solo originale (manca/diverso nel render); curva; n=8; max 20.1; (x=640, y=370); baricentro (640,371)
  - solo render (in più/spostato); curva; n=71; max 19.2; (x=634, y=104); baricentro (633,104)
- `<text>` nell'SVG: 59. Elenco: 2,5 | 3 | 2,5 | 2,5 | 3 | 3 | 2,5 | 2,5 | 3 | 4 | 2 | 4 | 1 | 3 | 1 | 3 | 1 | 3 | 1 | 6 | 6 | 4 | 4 | 7 | 3 | 7 | 3 | 7 | 3 | 7 | 3 | 2,5 | 2,5 | 2,5 | 2,5 | 2,5 | 2,5 | 7 | 7 | 3 | 3 | 3 | 3 | 5 | 5 | 4 | 5 | 5 | 5 | 5 | Aliquote attribuite al dietro del corpino | anatomico con il sistema scalare e il | metodo P1 (proporzionale). | Aliquote attribuite al davanti del corpino | anatomico con il sistema scalare e il | metodo P1. | Aliquote attribuite alla manica del corpino | anatomico con il sistema scalare e il | metodo P1.

### image8 (813×424) — DA CORREGGERE
- Larghezza mediana tratto (px4x) orig/render: 4.0/4.0. Cluster fuori limite totali: 162.
- Peggiori cluster (tipo, n punti scheletro, scarto max px4x, coordinate in px originale):
  - solo originale (manca/diverso nel render); curva; n=850; max 22.5; (x=498, y=134); baricentro (492,171)
  - solo render (in più/spostato); retta; n=79; max 21.4; (x=701, y=87); baricentro (701,83)
  - solo originale (manca/diverso nel render); curva; n=1841; max 21.0; (x=373, y=303); baricentro (386,278)
  - solo originale (manca/diverso nel render); curva; n=584; max 16.5; (x=376, y=62); baricentro (386,80)
  - solo render (in più/spostato); curva; n=5502; max 16.0; (x=100, y=217); baricentro (130,181)
  - solo originale (manca/diverso nel render); curva; n=1358; max 15.6; (x=664, y=44); baricentro (656,68)
  - solo render (in più/spostato); curva; n=109; max 14.8; (x=410, y=243); baricentro (414,252)
  - solo render (in più/spostato); curva; n=23; max 12.2; (x=490, y=224); baricentro (490,224)
- `<text>` nell'SVG: 24. Elenco: Sviluppo | del | dietro | che | rispetta | le | aliquote | indicate. | Sviluppo | del | davanti | che | rispetta | le | aliquote | indicate. | Sviluppo | della | manica | che | rispetta | le | aliquote | indicate.

### image11 (551×532) — DA CORREGGERE
- Larghezza mediana tratto (px4x) orig/render: 5.7/4.0. Cluster fuori limite totali: 110.
- Peggiori cluster (tipo, n punti scheletro, scarto max px4x, coordinate in px originale):
  - solo render (in più/spostato); retta; n=137; max 62.4; (x=167, y=256); baricentro (166,255)
  - solo render (in più/spostato); curva; n=47; max 22.0; (x=352, y=398); baricentro (353,397)
  - solo render (in più/spostato); curva; n=42; max 21.1; (x=448, y=391); baricentro (448,391)
  - solo render (in più/spostato); curva; n=44; max 17.3; (x=360, y=281); baricentro (360,282)
  - solo originale (manca/diverso nel render); curva; n=28; max 16.1; (x=115, y=120); baricentro (114,124)
  - solo render (in più/spostato); curva; n=62; max 14.0; (x=491, y=79); baricentro (491,84)
  - solo render (in più/spostato); curva; n=46; max 14.0; (x=491, y=218); baricentro (491,220)
  - solo render (in più/spostato); curva; n=38; max 14.0; (x=482, y=298); baricentro (482,300)
- `<text>` nell'SVG: 39. Elenco: 2,5 | 2,5 | 2,5 | 4 | 3 | 4 | 4 | 1 | 4 | 4 | 8 | 7 | 4 | 3 | 7 | 11 | 3 | 4 | 2,5 | 2,5 | 7 | 8 | 3 | 4 | 5 | 5 | start | start | La taglia di partenza è una 46 regolare. | Le aliquote dei livelli sono a scalare. | Le aliquote di larghezza sono a scalare per | le taglie inferiori e calibrate per le taglie | superiori. | La taglia base è una 46 regolare. | La taglia inferiore è una 42 ottenuta con il | sistema scalare. | La taglia superiore è una 50 ottenuta coi | livelli dello scalare e le larghezze del | calibrato.

### image12 (566×502) — DA CORREGGERE
- Larghezza mediana tratto (px4x) orig/render: 4.5/4.0. Cluster fuori limite totali: 96.
- Peggiori cluster (tipo, n punti scheletro, scarto max px4x, coordinate in px originale):
  - solo originale (manca/diverso nel render); retta; n=25; max 43.0; (x=102, y=272); baricentro (106,272)
  - solo render (in più/spostato); curva; n=60; max 22.2; (x=450, y=383); baricentro (448,382)
  - solo render (in più/spostato); curva; n=29; max 15.1; (x=392, y=378); baricentro (392,378)
  - solo render (in più/spostato); curva; n=120; max 14.3; (x=453, y=377); baricentro (464,377)
  - solo render (in più/spostato); retta; n=20; max 11.2; (x=485, y=262); baricentro (485,262)
  - solo render (in più/spostato); curva; n=18; max 10.2; (x=489, y=166); baricentro (489,166)
  - solo render (in più/spostato); curva; n=16; max 9.1; (x=465, y=239); baricentro (465,238)
  - solo originale (manca/diverso nel render); curva; n=7; max 9.0; (x=123, y=180); baricentro (123,179)
- `<text>` nell'SVG: 33. Elenco: 2,5 | 2,5 | 2,5 | 4 | 4 | 4 | 3 | 1 | 4 | 4 | 8 | 7 | 2,5 | 11 | 7 | 3 | 7 | 4 | 8 | 5 | 5 | start | start | La taglia di partenza è una 46 regolare. | Le aliquote dei livelli sono a scalare. | Le aliquote di larghezza sono a scalare per | le taglie inferiori e calibrate per le taglie | superiori. | La taglia base è una 46 regolare. | La taglia inferiore è una 42 ottenuta con il | sistema scalare. | La taglia superiore è una 50 ottenuta coi livelli | dello scalare e le larghezze del calibrato.

### image13 (450×662) — DA CORREGGERE
- Larghezza mediana tratto (px4x) orig/render: 6.0/6.0. Cluster fuori limite totali: 178.
- Peggiori cluster (tipo, n punti scheletro, scarto max px4x, coordinate in px originale):
  - solo render (in più/spostato); retta; n=91; max 61.6; (x=446, y=8); baricentro (441,20)
  - solo originale (manca/diverso nel render); curva; n=99; max 10.0; (x=294, y=444); baricentro (294,446)
  - solo originale (manca/diverso nel render); curva; n=137; max 9.5; (x=289, y=387); baricentro (284,390)
  - solo originale (manca/diverso nel render); curva; n=90; max 8.9; (x=302, y=400); baricentro (308,401)
  - solo render (in più/spostato); curva; n=8; max 7.0; (x=52, y=96); baricentro (52,94)
  - solo render (in più/spostato); curva; n=92; max 6.7; (x=176, y=223); baricentro (180,215)
  - solo render (in più/spostato); curva; n=90; max 6.7; (x=181, y=521); baricentro (185,514)
  - solo render (in più/spostato); curva; n=130; max 6.4; (x=297, y=398); baricentro (296,396)
- `<text>` nell'SVG: 102. Elenco: Esempio di procedimento manuale | 2,5 | 4 | DF | DF | DF | DF | Fase | 1. | Apporre | le | aliquote | sul | punto | da | sviluppare. | Fase | 2. | Tracciare | la | linea | parallela | al | DF | (asse | y), | passante | per | il | punto | da | sviluppare | e | applicare | le | aliquote | relative | ai | livelli | (2,5 | mm | per | taglia). | Fase | 3. | Inviare, | da | ogni | punto | di | livello, | le | perpendicolari | al | DF | e | su | ogni | perpendicolare | applicare | le | aliquote | di | larghezza | (4 | mm | per | taglia). | Fase | 4. | Tracciare | la | linea | obliqua | di | controllo

### image14 (633×464) — DA CORREGGERE
- Larghezza mediana tratto (px4x) orig/render: 6.0/4.0. Cluster fuori limite totali: 109.
- Peggiori cluster (tipo, n punti scheletro, scarto max px4x, coordinate in px originale):
  - solo originale (manca/diverso nel render); curva; n=181; max 18.0; (x=212, y=168); baricentro (214,166)
  - solo render (in più/spostato); curva; n=120; max 16.3; (x=146, y=307); baricentro (148,312)
  - solo render (in più/spostato); curva; n=322; max 16.1; (x=187, y=46); baricentro (184,47)
  - solo render (in più/spostato); curva; n=150; max 16.0; (x=64, y=168); baricentro (73,170)
  - solo render (in più/spostato); curva; n=39; max 15.7; (x=174, y=308); baricentro (171,311)
  - solo originale (manca/diverso nel render); curva; n=34; max 14.9; (x=174, y=317); baricentro (172,314)
  - solo render (in più/spostato); curva; n=76; max 13.0; (x=163, y=393); baricentro (162,400)
  - solo render (in più/spostato); curva; n=75; max 13.0; (x=157, y=393); baricentro (158,400)
- `<text>` nell'SVG: 10. Elenco: 0 mm | 7 mm | start | start | Punto 29 | Lo start verticale è posto al centro delle due | riprese, mentre lo start orizzontale sulla linea | del torace. Nello sviluppo digitale questi | elementi non sono evidenziati, ma qui sono | riportati a scopo puramente didattico.

### image15 (634×465) — DA CORREGGERE
- Larghezza mediana tratto (px4x) orig/render: 6.0/4.0. Cluster fuori limite totali: 98.
- Peggiori cluster (tipo, n punti scheletro, scarto max px4x, coordinate in px originale):
  - solo originale (manca/diverso nel render); retta; n=24; max 32.5; (x=290, y=121); baricentro (292,119)
  - solo render (in più/spostato); curva; n=137; max 16.5; (x=326, y=88); baricentro (324,95)
  - solo render (in più/spostato); curva; n=52; max 15.6; (x=188, y=170); baricentro (183,172)
  - solo originale (manca/diverso nel render); curva; n=176; max 15.0; (x=333, y=236); baricentro (322,240)
  - solo render (in più/spostato); curva; n=238; max 13.3; (x=450, y=201); baricentro (448,206)
  - solo render (in più/spostato); curva; n=75; max 13.0; (x=181, y=192); baricentro (182,193)
  - solo render (in più/spostato); curva; n=145; max 12.0; (x=98, y=180); baricentro (94,183)
  - solo originale (manca/diverso nel render); curva; n=453; max 10.3; (x=442, y=209); baricentro (431,220)
- `<text>` nell'SVG: 11. Elenco: 7 mm | 0 mm | start | start | Punto 29 | Lo start orizzontale è posto al centro delle | due riprese, mentre lo start verticale sulla | linea del torace. Nello sviluppo digitale | questi elementi non sono evidenziati, | ma qui sono riportati a scopo puramente | didattico.

### image17 (624×712) — DA CORREGGERE
- Larghezza mediana tratto (px4x) orig/render: 6.0/4.0. Cluster fuori limite totali: 151.
- Peggiori cluster (tipo, n punti scheletro, scarto max px4x, coordinate in px originale):
  - solo originale (manca/diverso nel render); retta; n=1071; max 44.6; (x=512, y=72); baricentro (567,115)
  - solo render (in più/spostato); curva; n=28; max 26.5; (x=329, y=305); baricentro (332,305)
  - solo render (in più/spostato); curva; n=45; max 24.0; (x=282, y=430); baricentro (282,430)
  - solo render (in più/spostato); curva; n=40; max 22.6; (x=191, y=74); baricentro (191,74)
  - solo render (in più/spostato); curva; n=57; max 18.7; (x=198, y=680); baricentro (198,684)
  - solo render (in più/spostato); curva; n=753; max 16.0; (x=468, y=270); baricentro (473,286)
  - solo render (in più/spostato); curva; n=60; max 15.1; (x=323, y=308); baricentro (323,312)
  - solo render (in più/spostato); curva; n=437; max 15.0; (x=468, y=181); baricentro (464,193)
- `<text>` nell'SVG: 38. Elenco: Parte | Aliquote | Sviluppo | Davanti | Taschino* | Mascherina | taschino | 3 | 2 | 3 | 2,5 | 4 | 1 | 4 | 7 | 3 | 7 | 5 | 5 | 1,5 | 1,5 | 1,5 | 1,5 | 2 | 2 | 3 | 1,5 | 4 | 1,5 | 7 | 1,5 | 1,5 | 2 | 2 | 3 | 7 | 5 | 5

### image18 (663×631) — DA CORREGGERE
- Larghezza mediana tratto (px4x) orig/render: 6.0/4.0. Cluster fuori limite totali: 106.
- Peggiori cluster (tipo, n punti scheletro, scarto max px4x, coordinate in px originale):
  - solo render (in più/spostato); curva; n=47; max 24.3; (x=200, y=397); baricentro (200,396)
  - solo render (in più/spostato); curva; n=81; max 23.0; (x=504, y=464); baricentro (501,464)
  - solo render (in più/spostato); curva; n=26; max 22.4; (x=321, y=395); baricentro (321,397)
  - solo render (in più/spostato); curva; n=28; max 22.0; (x=315, y=186); baricentro (315,184)
  - solo render (in più/spostato); curva; n=37; max 21.8; (x=222, y=468); baricentro (222,468)
  - solo render (in più/spostato); curva; n=27; max 20.0; (x=321, y=191); baricentro (323,191)
  - solo render (in più/spostato); curva; n=67; max 17.3; (x=245, y=394); baricentro (245,397)
  - solo originale (manca/diverso nel render); curva; n=2936; max 14.8; (x=597, y=192); baricentro (498,226)
- `<text>` nell'SVG: 35. Elenco: Parte | Aliquote | Sviluppo | Colletto | Manica | Polsino | Sparato | 1 | 1 | 6 | 6 | 3 | 2,5 | 1 | 1 | 3 | 3 | 6 | 6 | 1 | 5 | 3 | 3 | 2 | 5 | 5 | 1 | 5 | 5 | 1 | 5 | 2 | 5 | 6 | 6

## Difetti osservati a vista (sovrapposizioni e confronto affiancato)
- **image6**: (1) Metodo C: spalla/scollo in alto con sfumatura/“sbavatura” non presente nell'originale e linea di spalla diversa; (2) Metodo F: l'estremo superiore dei fasci al giro manica ha forma diversa (curva che si apre invece di chiudersi sulla riga del petto), fascio laterale sinistro sotto il petto con attacco sbagliato; (3) Garodo P1/Metodo P2: spalla e angolo in basso a destra con fasci non coincidenti (rosso fuori dal viola); (4) tacche tratteggiate di Metodo F in basso e Metodo C in alto resa come tratto pieno ispessito; (5) didascalie: font serif dell'originale sostituito da Figtree (richiesto «identico»), a capo diversi in Metodo C/F e Metodo P2 («ferma. È poco usato.» in fondo), glifo «È» con interlinea diversa. Il corsivo/grassetto dei titoli («Garodo P1.») ok come Bold.
- **image7**: geometria dei contorni buona (viola); assi centrali e linee di livello nel render più spessi/scuri (blu in più); frecce con punte poco diverse; vari puntini/tacche presenti.
- **image8**: tutti e tre i disegni con fasci a bande: scarti sistematici 1–3 px in orizzontale e dash dell'originale (aliasing) non riprodotti; è l'approssimazione dichiarata dall'autore ma fuori tolleranza.
- **image13**: linee di costruzione del 4° pannello troppo spesse (≈ doppio) e di grigio più scuro; curva più a sinistra del 4° pannello ondulata invece che liscia; punto grande e puntini ok.
- **image11/12/14/15/17/18**: scarti locali elencati sopra; non ho potuto ispezionare ogni cluster a vista (vedi non verificato).

## NON verificato
- Posizione delle scritte entro 2 px e uguaglianza esatta di ogni cifra/quota: solo OCR e confronto dell'elenco, cifre piccole non lette in modo affidabile. In image11/12 le etichette 42/46/50 risultano solo nelle didascalie (SVG idem), coerente con l'OCR, ma non ho confrontato ogni quota (1, 4, 7, 8, 11…) con la posizione originale.
- Colori campionati riquadro per riquadro (image17/18 tabelle e riempimenti, banda arancione image13, sfumature image6): solo confronto visivo.
- Ispezione a vista di image11, 12, 14, 15, 17, 18 limitata ai numeri (non ho aperto le loro sovrapposizioni una per una).
- Frecce/tacche mancanti individualmente: coperte solo se compaiono come cluster «solo originale».
- La distinzione retta/curva è euristica; i valori p99 in image6 e image8 sono gonfiati dalla fusione delle bande a 4x.


---
# Giro 2, px sorgente (SVG ricontrollati dopo le correzioni)

Il giro 1 qui sopra è superato: le soglie del giro 1 erano a 4x (1,5/2 px) e quindi 4 volte più severe del criterio della master. **Criterio giro 2:** rette 1,5 px e curve 2 px **in pixel sorgente (1x)** = 6 / 8 px a 4x.

## Metodo giro 2
- Render Chromium 4x (Figtree), originale cubica 4x; maschera di tratto grigio<205 o saturo; testo dell'SVG escluso (bbox dilatati). Tutte le distanze sono divise per 4 e riportate in **px sorgente**.
- **Metrica A (scheletro, come richiesto)**: distanza bidirezionale scheletro→scheletro; fuori limite = rette >1,5 px, curve >2 px; cluster con ≥4 punti fuori limite (retta/curva con euristica di linearità locale). **Nei fasci di linee parallele lo scheletro è ambiguo** (le bande si fondono) e dà falsi allarmi.
- **Metrica B (maschera, più robusta)**: distanza di ogni pixel d'inchiostro dell'una dall'inchiostro dell'altra; riportati p99, max, n. pixel >1,5 e >2 px e cluster >2 px (≥12 px di maschera). È la metrica su cui baso l'esito, perché non dipende dallo scheletro.
- **Scritte**: posizione = spostamento (±8 px) che massimizza la sovrapposizione dell'inchiostro del testo reso (SVG con solo `<text>`) con l'inchiostro originale. Etichette numeriche e brevi: spostamento max ≤2 px in tutte le figure (fuori da questo: falsi positivi verificati a vista: image11 '7' a (52,173), image17 '1' a (306,97), image7 '5' a (369,370), image14 'start' a (148,43), vedi ritagli). Le didascalie in Figtree al posto del serif hanno glifi di larghezza diversa: l'allineamento è dato dall'inizio riga (≤2 px) e non dalla larghezza. Intestazioni bianche su arancio (image17/18) e titolo di image13: non misurabili con la soglia di grigio, confrontate a vista (stessa posizione entro ~2 px, stesso testo).
- **Cifre/quote una per una** (ritaglio affiancato originale/render): image7, 11, 12, 13 integralmente: tutte le cifre e le quote coincidono per valore e posizione; nessuna mancante né in più (7: 2,5/4/1/7/3/5/6 ecc. tutti; 11/12: 2,5/4/3/1/8/7/11/5 e 'start' ciano; 13: '2,5', '4', 'DF'×4, banda e didascalie con 'Fase 1–4', '2,5 mm', '4 mm'). image17/18: righe di intestazione e prima riga viste a vista, coerenti; il resto solo OCR (giro 1). image14/15: testi e 'Punto 29', '0 mm', '7 mm' presenti.
- **Colori**: campionati i riempimenti saturi più grandi (mediana per regione): banda arancio image13/17/18 (239,125,37) = identico (Δ0–1); fasci rosati image6 Δ1–10 su 255 (6 regioni, tutti entro 10); 'start' ciano identico a vista. Linee grigie/nere: confronto sull'inchiostro (grigio minimo e inchiostro medio): render più scuro in image8, 14, 15, 17, 18 (inchiostro medio +30–55%), simile in 7, 11, 12, 13.
- Nessun `<image>`/raster, viewBox uguale all'originale in tutti (giro 1, ricontrollo valido: file riscritti ma stesse dimensioni; width/height confermate dal render con la stessa viewport).

## Tabella giro 2 (px sorgente)
| Figura | Esito | A: o→r p99/max · r→o p99/max (scheletro) | punti scheletro fuori limite (o→r / r→o) | B: maschera p99/max (o→r · r→o) | px maschera >2 px |
|---|---|---|---|---|---|
| image6 | **DA CORREGGERE** | 12.0/24.72 · 10.99/19.75 | 22739/219822 · 25500/221295 | 2.0/19.75 · 1.75/17.27 | 59557 · 35731 |
| image7 | **OK con residui** | 0.9/5.77 · 1.0/2.55 | 12/20493 · 14/21116 | 0.56/5.25 · 0.75/2.5 | 28 · 14 |
| image8 | **OK con residui** | 2.25/5.62 · 2.25/5.34 | 745/50163 · 899/56767 | 1.5/5.77 · 1.9/5.27 | 874 · 1671 |
| image11 | **OK con residui** | 0.9/4.03 · 1.25/15.51 | 13/17389 · 113/17954 | 0.71/3.76 · 0.75/15.26 | 27 · 208 |
| image12 | **OK con residui** | 1.12/2.25 · 1.0/1.58 | 0/19296 · 0/19739 | 0.71/1.75 · 0.56/1.41 | 0 · 0 |
| image13 | **OK con residui** | 1.0/4.25 · 1.6/16.09 | 124/30066 · 250/30400 | 0.79/4.12 · 0.75/2.24 | 414 · 32 |
| image14 | **OK con residui** | 1.52/4.25 · 2.14/4.24 | 141/29967 · 350/29569 | 1.0/4.25 · 0.56/2.51 | 486 · 15 |
| image15 | **OK con residui** | 1.41/3.75 · 1.77/4.12 | 83/28931 · 168/29044 | 0.9/3.5 · 0.71/2.51 | 320 · 17 |
| image17 | **DA CORREGGERE** | 1.6/6.64 · 2.75/6.62 | 329/40240 · 1291/41899 | 0.75/6.32 · 1.0/5.4 | 1245 · 916 |
| image18 | **DA CORREGGERE** | 2.03/4.83 · 1.95/6.08 | 425/38959 · 319/38455 | 0.9/3.95 · 0.9/5.75 | 835 · 1113 |

Legenda esiti: OK con residui = nessuna linea mancante/in più, nessuna scritta sbagliata, nessuno scarto >3 px su tratti estesi; i residui sono elencati e non bloccano. DA CORREGGERE = linee mancanti o troncate, o scarti >3 px su tratti estesi.

## Cluster fuori limite per figura (coordinate sorgente x,y; scheletro A e maschera B)

### image6 — DA CORREGGERE
- A (scheletro), dal peggiore: o→r curva max 24.72 px, 1329 pt, box x1031–1138 y38–103; o→r retta max 20.25 px, 284 pt, box x1784–1804 y1260–1313; o→r retta max 16.75 px, 63 pt, box x563–578 y773–786; o→r curva max 16.73 px, 118 pt, box x567–582 y687–691; r→o curva max 19.75 px, 1724 pt, box x541–611 y85–166; r→o retta max 17.3 px, 66 pt, box x840–841 y282–299; r→o curva max 15.1 px, 751 pt, box x2215–2305 y24–67; r→o curva max 13.53 px, 7177 pt, box x688–778 y503–1313
- B (maschera) cluster >2 px: o→r 6654 px, max 9.4 px @(735,522); o→r 6279 px, max 19.8 px @(1802,1294); o→r 3664 px, max 13.3 px @(186,1031); o→r 3362 px, max 9.0 px @(1053,94); o→r 3259 px, max 4.3 px @(1460,98); r→o 6252 px, max 4.2 px @(254,1322); r→o 2240 px, max 3.3 px @(1374,251); r→o 1480 px, max 3.0 px @(1407,500); r→o 1231 px, max 7.5 px @(1752,1283); r→o 1214 px, max 3.4 px @(2024,463)
- Residui/difetti a vista: Fasci di aliquote con terminazioni sbagliate su tratti estesi: scollo/giro manica di Metodo C (fascio a ventaglio sbavato, cluster (1053,94) 9 px e (735,522) 9–10 px), giro manica di Metodo F (fascio sfumato con code tozze, (1926,507) 14,5 px), angoli dell'orlo (545,1273) 10 px e (1802,1294) 20 px (strisce orizzontali di lunghezza/posizione diversa), lato sinistro Garodo P1 (186,1031) 13 px (fasci in meno o spostati). Fondo originale grigio-chiaro (~#f5f7f6) reso bianco puro (voluto dal CLAUDE.md, segnalato). Didascalie in Figtree al posto del serif (richiesto).

### image7 — OK con residui
- A (scheletro), dal peggiore: o→r retta max 5.77 px, 5 pt, box x377–381 y154–155; o→r retta max 3.25 px, 7 pt, box x166–166 y91–93; r→o curva max 2.55 px, 4 pt, box x367–372 y364–364; r→o curva max 2.51 px, 5 pt, box x198–198 y263–265; r→o retta max 2.46 px, 5 pt, box x193–194 y351–351
- B (maschera) cluster >2 px: r→o 12 px, max 2.5 px @(198,264)
- Residui/difetti a vista: Colore/spessore: cifre e frecce nere più scure e un po' più grasse dell'originale (grigio ~#777), linee di contorno più chiare dell'originale. Cluster minuscoli: (379,155) retta 5,8 px (5 punti), (166,92) retta 3,3 px; (198,264) curva 2,5 px.

### image8 — OK con residui
- A (scheletro), dal peggiore: o→r curva max 5.62 px, 83 pt, box x489–503 y134–138; o→r curva max 3.91 px, 212 pt, box x662–692 y24–50; o→r curva max 3.02 px, 32 pt, box x718–724 y24–31; o→r curva max 2.85 px, 4 pt, box x477–478 y237–237; r→o retta max 5.34 px, 33 pt, box x701–701 y83–91; r→o curva max 4.0 px, 22 pt, box x100–100 y214–220; r→o curva max 4.0 px, 20 pt, box x87–87 y299–305; r→o curva max 3.81 px, 40 pt, box x170–183 y16–24
- B (maschera) cluster >2 px: o→r 430 px, max 5.8 px @(497,135); o→r 84 px, max 2.2 px @(212,314); o→r 73 px, max 2.8 px @(212,225); o→r 60 px, max 2.5 px @(213,200); o→r 49 px, max 2.5 px @(426,256); r→o 576 px, max 3.4 px @(138,323); r→o 314 px, max 2.9 px @(177,330); r→o 111 px, max 5.3 px @(701,87); r→o 83 px, max 4.0 px @(88,302); r→o 70 px, max 4.0 px @(100,217)
- Residui/difetti a vista: Bande aliasate approssimate: curva (497,135) 5,8 px (430 px di maschera), (701,87) retta 5,3 px, (138,323) 3,4 px, (88,302) e (100,217) 4 px; p99 maschera 1,5/1,9 px. Didascalie più scure dell'originale (grigio più scuro).

### image11 — OK con residui
- A (scheletro), dal peggiore: o→r curva max 4.03 px, 9 pt, box x112–114 y120–126; o→r curva max 2.76 px, 4 pt, box x488–489 y279–285; r→o retta max 15.51 px, 113 pt, box x165–165 y241–269
- B (maschera) cluster >2 px: o→r 14 px, max 3.8 px @(114,121); r→o 204 px, max 15.3 px @(165,255)
- Residui/difetti a vista: Cluster solo originale (114,121) curva 3,8 px (14 px maschera). 'Solo render' (165,255) retta 15 px = ARTEFATTO di soglia: la linea verticale grigia è identica a vista (ritaglio affiancato). Linea orizzontale petto: in alcuni tratti originale più chiara. Didascalie in Figtree.

### image12 — OK con residui
- A (scheletro), dal peggiore: nessun cluster fuori limite
- B (maschera) cluster >2 px: nessuno
- Residui/difetti a vista: Nessun punto oltre limite (maschera: p99 0,7/0,6, max 1,75). Residuo: la linea di pince/cucitura destra del davanti nel render appare più scura/spessa che nell'originale (grigio); lacune dei tratteggi chiari dei fasci rese continue o viceversa.

### image13 — OK con residui
- A (scheletro), dal peggiore: o→r curva max 4.25 px, 116 pt, box x278–290 y388–422; o→r curva max 2.3 px, 8 pt, box x287–289 y387–387; r→o retta max 16.09 px, 43 pt, box x436–447 y8–18; r→o curva max 15.74 px, 125 pt, box x2–14 y8–29; r→o curva max 2.5 px, 54 pt, box x281–291 y388–407; r→o curva max 2.37 px, 28 pt, box x293–295 y425–438
- B (maschera) cluster >2 px: o→r 414 px, max 4.1 px @(285,404); r→o 32 px, max 2.2 px @(284,394)
- Residui/difetti a vista: Curva sinistra pannello 4: cluster (285,404) 4,1 px, 414 px di maschera (scheletro 116 punti) e (288,387) 2,3 px; linee di costruzione ora entro 2,5 px. Banda arancione e frame: colore identico (239,125,37). Didascalie e titolo in Figtree al posto del serif (richiesto); titolo bianco su banda ok ma non misurabile con soglia grigia.

### image14 — OK con residui
- A (scheletro), dal peggiore: o→r curva max 4.25 px, 107 pt, box x212–214 y155–171; o→r curva max 3.76 px, 8 pt, box x171–173 y315–317; o→r curva max 2.51 px, 6 pt, box x209–221 y70–77; o→r curva max 2.5 px, 7 pt, box x65–77 y56–65; r→o curva max 4.24 px, 65 pt, box x145–152 y307–318; r→o curva max 4.01 px, 32 pt, box x64–83 y165–173; r→o curva max 3.91 px, 8 pt, box x172–174 y308–309; r→o curva max 3.64 px, 102 pt, box x176–192 y31–55
- B (maschera) cluster >2 px: o→r 284 px, max 4.2 px @(212,163); o→r 188 px, max 4.0 px @(173,314); r→o 15 px, max 2.5 px @(64,167)
- Residui/difetti a vista: Colore/spessore: i fasci e le linee sono nere/grigio scuro (≈#222) e più spessi, l'originale è grigio chiaro sottile (min grigio 116 vs 43): differenza di colore ben visibile. Geometria: (212,163) curva 4,2 px (284 px maschera), (173,314) 4,0 px; r→o (147,312) 4,2 px, (181,43) 3,6 px.

### image15 — OK con residui
- A (scheletro), dal peggiore: o→r curva max 3.75 px, 56 pt, box x323–336 y235–237; o→r curva max 2.57 px, 15 pt, box x435–443 y207–211; o→r curva max 2.51 px, 8 pt, box x427–435 y91–97; o→r curva max 2.24 px, 4 pt, box x179–180 y195–196; r→o curva max 4.12 px, 39 pt, box x321–329 y87–106; r→o curva max 3.89 px, 9 pt, box x185–187 y169–170; r→o curva max 3.25 px, 19 pt, box x177–185 y191–198; r→o curva max 3.25 px, 47 pt, box x443–465 y199–211
- B (maschera) cluster >2 px: o→r 218 px, max 3.5 px @(329,235); o→r 75 px, max 3.5 px @(181,197); o→r 19 px, max 2.2 px @(440,209); r→o 17 px, max 2.5 px @(326,87)
- Residui/difetti a vista: Come image14: colore/spessore troppo scuro. Geometria: (329,235) 3,5 px (218 px maschera), (181,197) 3,5 px; r→o (324,94) 4,1 px, (456,203) 3,3 px. Orlo basso: fasci con scarti 1–3 px.

### image17 — DA CORREGGERE
- A (scheletro), dal peggiore: o→r curva max 6.64 px, 218 pt, box x564–577 y114–130; o→r curva max 5.26 px, 76 pt, box x517–527 y59–67; o→r curva max 2.76 px, 6 pt, box x577–578 y71–73; o→r retta max 2.75 px, 10 pt, box x540–542 y379–379; r→o curva max 6.62 px, 37 pt, box x322–334 y305–310; r→o curva max 6.01 px, 32 pt, box x282–282 y425–434; r→o curva max 5.64 px, 32 pt, box x190–191 y69–78; r→o curva max 4.74 px, 24 pt, box x197–197 y676–688
- B (maschera) cluster >2 px: o→r 949 px, max 6.3 px @(571,121); o→r 197 px, max 4.0 px @(521,64); o→r 41 px, max 3.2 px @(579,71); o→r 37 px, max 2.5 px @(509,79); o→r 19 px, max 2.4 px @(541,379); r→o 236 px, max 2.8 px @(583,561); r→o 154 px, max 5.1 px @(282,431); r→o 148 px, max 5.4 px @(329,305); r→o 123 px, max 4.4 px @(191,73); r→o 97 px, max 4.0 px @(197,680)
- Residui/difetti a vista: Frecce incomplete/tratteggiate: aste di frecce '↑3', '↑2,5', '3←', '→4' ecc. rese come puntini o troncate, punte ridotte (cella Aliquote riga 1, vedi ritaglio); linee di tabella e tratti molto più neri/spessi dell'originale grigio; fascio della colonna Sviluppo: spalla (571,121) 6,3 px su 949 px di maschera, (521,64) 4,0 px, (282,431) 5,1 px, (329,305) 5,4 px, (191,73) 4,4 px. Non ho ispezionato a vista le celle in basso (taschino/mascherina).

### image18 — DA CORREGGERE
- A (scheletro), dal peggiore: o→r curva max 4.83 px, 67 pt, box x585–592 y362–371; o→r curva max 4.37 px, 78 pt, box x473–485 y175–188; o→r curva max 3.09 px, 94 pt, box x573–604 y180–203; o→r curva max 3.0 px, 127 pt, box x506–543 y153–164; r→o curva max 6.08 px, 38 pt, box x200–200 y391–402; r→o curva max 5.76 px, 31 pt, box x499–512 y463–463; r→o curva max 5.59 px, 24 pt, box x321–321 y393–399; r→o curva max 5.53 px, 30 pt, box x217–225 y468–468
- B (maschera) cluster >2 px: o→r 248 px, max 4.0 px @(476,181); o→r 205 px, max 2.5 px @(533,155); o→r 175 px, max 3.9 px @(591,367); o→r 119 px, max 3.6 px @(453,195); o→r 69 px, max 2.8 px @(597,191); r→o 282 px, max 5.2 px @(318,188); r→o 184 px, max 5.8 px @(200,396); r→o 179 px, max 5.6 px @(503,463); r→o 139 px, max 4.8 px @(221,468); r→o 134 px, max 5.2 px @(321,395)
- Residui/difetti a vista: Frecce incomplete: '↑1' sopra Colletto con asta a puntini, '→6' superiore senza asta, '→3' tozza; linee molto più nere/spesse; manica: fasci con scarti fino a 5,8 px (200,396), (503,463) 5,6, (318,188) 5,2, (221,468) 4,8, (476,181) 4,0 e (591,367) 3,9 (o→r).

## Riepilogo giro 2
| Figura | Esito | Motivo in breve |
|---|---|---|
| image6 | DA CORREGGERE | fasci con terminazioni sbagliate a collo, giro manica e angoli orlo (scarti 9–20 px su tratti estesi) |
| image7 | OK con residui | solo colore/spessore di cifre e linee |
| image8 | OK con residui | bande aliasate, scarti locali fino a 5,8 px su pochi tratti, didascalie più scure |
| image11 | OK con residui | cluster 3,8 px; l'allarme a (165,255) è un artefatto di soglia |
| image12 | OK con residui | geometria entro limite; linea pince più scura |
| image13 | OK con residui | curva pannello 4 (285,404) 4,1 px; font didascalie |
| image14 | OK con residui | geometria 4 px locali; colore linee troppo scuro (visibile) |
| image15 | OK con residui | geometria 3,5 px locali; colore linee troppo scuro (visibile) |
| image17 | DA CORREGGERE | frecce troncate/puntinate, linee troppo nere, fascio spalla 6,3 px |
| image18 | DA CORREGGERE | frecce troncate/puntinate, linee troppo nere, manica fino a 5,8 px |

## NON verificato nel giro 2
- image17/18: celle in basso e ogni cifra una per una (solo OCR del giro 1 e ritaglio della riga d'intestazione/prima riga); image14/15/17/18 solo sovrapposizione + ritagli parziali, non ogni quota.
- La classificazione retta/curva dei cluster è euristica; per image6 e image8 i cluster sul fascio sono dominati dall'ambiguità dello scheletro (usare la metrica B).
- Colori di linee grigie solo come inchiostro medio e confronto a vista, non campionati linea per linea.
- Non ho modificato gli SVG. File di lavoro: /tmp/ck (ck2.py, mk.py, tx.py, ov*.png, k6.png, sb*.png).


---
# Giro 3 (image6, 14, 15, 17, 18 rimisurate dopo le modifiche; px sorgente)

Stesso metodo del giro 2: metrica A (scheletro, rette 1,5 / curve 2 px sorgente) e metrica B (maschera, base dell'esito). Più sovrapposizioni e ritagli affiancati a vista; image6 anche resa a 1300 e 700 px di larghezza (dimensione in slide). SVG non modificati.

## Tabella giro 3
| Figura | Esito | A scheletro p99/max (o→r · r→o) | punti fuori limite (o→r · r→o) | B maschera p99/max (o→r · r→o) | px >2 px (o→r · r→o) |
|---|---|---|---|---|---|
| image6 | **OK con residui** | 10.26/16.75 · 11.1/21.8 | 16405/219822 · 31934/239026 | 0.75/13.34 · 1.27/7.0 | 17763 · 5171 |
| image14 | **OK con residui** | 1.58/4.25 · 2.14/4.07 | 144/29967 · 357/29778 | 1.25/4.5 · 0.5/2.51 | 667 · 15 |
| image15 | **OK con residui** | 1.35/3.75 · 1.77/4.12 | 84/28931 · 163/29220 | 1.25/3.81 · 0.5/2.51 | 484 · 17 |
| image17 | **DA CORREGGERE** | 1.46/6.31 · 2.75/6.64 | 241/40240 · 1117/41994 | 0.79/6.6 · 0.56/5.5 | 1491 · 340 |
| image18 | **DA CORREGGERE** | 1.82/4.07 · 1.77/6.1 | 347/38959 · 317/39094 | 1.03/4.25 · 0.5/5.75 | 1265 · 573 |

## Cluster fuori limite (coordinate sorgente)

### image6 — OK con residui
- B (maschera) >2 px, px/max/centro: o→r 3664 px, 13.3 px @(186,1031); o→r 1771 px, 10.1 px @(545,1273); o→r 1639 px, 8.4 px @(241,148); o→r 1464 px, 11.0 px @(156,1274); o→r 1439 px, 8.5 px @(1113,1269); o→r 1400 px, 7.3 px @(211,506); r→o 943 px, 5.1 px @(186,533); r→o 382 px, 2.9 px @(249,447); r→o 294 px, 3.1 px @(208,916); r→o 293 px, 2.8 px @(1373,243); r→o 269 px, 2.7 px @(195,681); r→o 265 px, 2.5 px @(1114,983)
- A (scheletro): o→r retta 16.75 px, 63 pt, x563–578 y773–786; o→r curva 16.73 px, 118 pt, x567–582 y687–691; o→r curva 16.6 px, 906 pt, x170–207 y964–1102; o→r curva 14.76 px, 1049 pt, x1032–1138 y38–103; r→o curva 21.8 px, 2197 pt, x541–614 y82–166; r→o curva 17.16 px, 5570 pt, x1355–1447 y96–398; r→o curva 15.77 px, 325 pt, x478–501 y84–100; r→o curva 15.57 px, 1328 pt, x2215–2308 y20–73

### image14 — OK con residui
- B (maschera) >2 px, px/max/centro: o→r 350 px, 4.5 px @(212,163); o→r 244 px, 4.5 px @(173,314); o→r 27 px, 2.8 px @(88,168); o→r 16 px, 2.4 px @(67,56); o→r 12 px, 2.4 px @(212,71); r→o 15 px, 2.5 px @(64,167)
- A (scheletro): o→r curva 4.25 px, 111 pt, x212–214 y155–171; o→r curva 3.64 px, 7 pt, x171–173 y315–317; o→r curva 2.57 px, 8 pt, x65–77 y56–65; o→r curva 2.3 px, 7 pt, x76–90 y166–169; r→o curva 4.07 px, 65 pt, x145–152 y307–318; r→o curva 4.03 px, 124 pt, x176–192 y31–55; r→o curva 4.03 px, 9 pt, x172–174 y308–309; r→o curva 4.01 px, 33 pt, x64–80 y165–173

### image15 — OK con residui
- B (maschera) >2 px, px/max/centro: o→r 272 px, 3.8 px @(329,236); o→r 116 px, 3.8 px @(181,196); o→r 57 px, 2.6 px @(440,209); o→r 24 px, 2.8 px @(177,170); r→o 17 px, 2.5 px @(326,87)
- A (scheletro): o→r curva 3.75 px, 53 pt, x323–336 y235–237; o→r curva 2.55 px, 9 pt, x427–435 y91–97; o→r curva 2.46 px, 14 pt, x436–443 y208–211; o→r curva 2.36 px, 4 pt, x420–422 y238–240; r→o curva 4.12 px, 38 pt, x321–329 y87–106; r→o curva 3.72 px, 6 pt, x185–187 y169–170; r→o curva 3.34 px, 49 pt, x443–465 y199–211; r→o curva 3.25 px, 19 pt, x177–185 y191–197

### image17 — DA CORREGGERE
- B (maschera) >2 px, px/max/centro: o→r 1020 px, 6.6 px @(571,121); o→r 383 px, 4.5 px @(518,68); o→r 58 px, 3.5 px @(579,71); o→r 17 px, 4.8 px @(313,506); r→o 72 px, 2.5 px @(583,557); r→o 67 px, 5.3 px @(330,304); r→o 60 px, 4.4 px @(191,73); r→o 42 px, 2.6 px @(593,209); r→o 40 px, 5.0 px @(282,432); r→o 27 px, 2.8 px @(307,114)
- A (scheletro): o→r curva 6.31 px, 177 pt, x564–577 y114–129; o→r retta 4.85 px, 6 pt, x313–314 y506–506; o→r curva 4.59 px, 53 pt, x517–526 y59–67; o→r curva 2.69 px, 5 pt, x577–578 y71–73; r→o curva 6.64 px, 25 pt, x323–334 y305–310; r→o curva 5.64 px, 23 pt, x191–191 y69–75; r→o curva 5.25 px, 13 pt, x282–282 y431–434; r→o curva 4.0 px, 145 pt, x462–468 y262–291

### image18 — DA CORREGGERE
- B (maschera) >2 px, px/max/centro: o→r 411 px, 2.8 px @(531,155); o→r 321 px, 4.2 px @(476,182); o→r 238 px, 4.2 px @(590,367); o→r 168 px, 4.0 px @(453,195); o→r 98 px, 3.0 px @(597,191); o→r 12 px, 2.3 px @(601,201); r→o 138 px, 5.1 px @(318,188); r→o 113 px, 5.8 px @(200,397); r→o 104 px, 5.6 px @(503,463); r→o 84 px, 5.2 px @(320,395); r→o 79 px, 4.8 px @(221,467); r→o 14 px, 2.4 px @(245,396)
- A (scheletro): o→r curva 4.07 px, 54 pt, x473–485 y180–184; o→r curva 3.64 px, 51 pt, x586–592 y362–371; o→r curva 3.0 px, 127 pt, x508–542 y153–160; o→r curva 3.0 px, 4 pt, x564–564 y366–367; r→o curva 6.1 px, 35 pt, x200–200 y391–402; r→o curva 5.76 px, 31 pt, x499–512 y463–464; r→o curva 5.62 px, 42 pt, x315–324 y180–191; r→o curva 5.59 px, 24 pt, x320–321 y393–399

## Verdetti a vista
- **image6 — OK con residui.** Mediana e p99 migliorati (maschera p99 0,75/1,27 px, prima 2,0/1,75); 0,3% dell'inchiostro oltre 2 px. A 1300 px di larghezza le quattro figure sono praticamente indistinguibili dall'originale; a 700 px idem. Residui: (1) toppe visibili come **chiazze pallide/fantasma** negli angoli dell'orlo (Garodo P1 e Metodo P2 in basso a destra, ritaglio (156,1274)/(545,1273)) e nel **giro manica di Metodo F** (1926,507) dove il ventaglio ha code sfumate; sono piccole (a 1300 px circa 10–15 px) ma si vedono se si guarda; (2) fasci spostati rispetto all'originale: (186,1031) 13 px su tratto sottile (3664 px di maschera, la banda sta più vicina al contorno scuro), (545,1273) 10 px, (241,148) 8,4 px, (156,1274) 11 px, (1113,1269) 8,5 px, (211,506) 7,3 px; (3) fondo grigio-chiaro dell'originale reso bianco (voluto); (4) didascalie in Figtree. Non è un esito 'OK' pieno: se si vuole togliere le chiazze serve ritoccare gli angoli orlo e il giro manica di Metodo F.
- **image14 — OK con residui.** Colore e spessore ora corretti (inchiostro medio 7,48 contro 7,04 dell'originale; prima +55%). Frecce rosse, 'start' ciano, '0 mm'/'7 mm' presenti e identici. Residui: linee dei fasci spezzate in segmenti (spezzettate/leggermente ondulate, mai grosse) e scarti locali: (212,163) 4,5 px, (173,314) 4,5 px, r→o (145–152,307–318) 4,1 px e (176–192,31–55) 4,0 px; pochi punti oltre 4 px.
- **image15 — OK con residui.** Come image14: inchiostro medio 7,34 contro 6,91; scarti locali (329,236) 3,8 px, (181,196) 3,8 px, r→o (321–329,87–106) 4,1 px, (443–465,199–211) 3,3 px; linee spezzettate.
- **image17 — DA CORREGGERE.** Colore ora allineato (inchiostro 8,17 contro 8,22) e le aste delle frecce ci sono, ma restano difetti visibili: (1) **punte di freccia rese come puntini/anelli** («↓5» sotto a (270,1420 nel ritaglio), «→1,5»), (2) la «1» di «1,5» a destra in basso è **in grassetto** (ink in più sulla cifra), (3) **tratti neri molto più spessi** dell'originale (grigio sottile) a sinistra del taschino e sul rettangolo della mascherina (cluster (571,121) 6,6 px su 1020 px di maschera; (518,68) 4,5 px su 383 px), (4) macchia quadrata nera nell'angolo della cella Sviluppo prima riga (≈(1335,640) nel ritaglio), (5) fascio a tratteggio della spalla reso come linee parallele, (6) fasci dell'orlo spezzettati. Scritte: spostamento ≤2 px.
- **image18 — DA CORREGGERE.** Colore a posto (8,03 contro 8,13), 'Colletto'/'Parte' ecc. ok, ma: (1) **punte di freccia a cerchietto/puntini** («↓5», «→1», «→2», «→6» con asta mancante in alto a destra del Colletto), (2) **segni spuri sopra le lettere di «Colletto»** (punti/accenti), (3) tacche a «Y» alla base della manica rese come tratti spessi ondulati e **macchie nere spesse** al centro dell'orlo (verticale ≈(1060,800) del ritaglio) e sul bordo, (4) manica: scarti (200,397) 5,8 px, (503,463) 5,6 px, (318,188) 5,2 px, (221,467) 4,8 px, (476,182) 4,2 px, (590,367) 4,2 px.

## Verifica frecce/tacche e spessori
- image14/15: frecce, tacche, punto rosso e assi presenti; linee non più nere/spesse (anzi spezzettate).
- image6: tacche tratteggiate e 'x' presenti in tutte e 4 le figure, 'start' presente.
- image17/18: frecce presenti ma con punte danneggiate (vedi sopra); spessori ancora eccessivi in alcune zone.

## Non verificato nel giro 3
- Cifre di image14/15/17/18 una per una (solo i testi principali e i ritagli mostrati); nel resto di image17/18 solo sovrapposizione.
- Lo spessore a 700 px di image17/18 non l'ho reso (solo image6 a 1300 e 700 px).
- Classificazione retta/curva euristica.


---
# Giro 4 (image17, image18 dopo il ritocco; px sorgente)

Metodo identico (maschera = base dell'esito, scheletro, sovrapposizioni, render a 700 px di larghezza). SVG non modificati.

| Figura | Esito | Maschera p99/max (o→r · r→o) | px >2 px | Scheletro p99/max (o→r · r→o) | inchiostro medio orig/render |
|---|---|---|---|---|---|
| image17 | **OK con residui** | 1.0/6.6 · 0.56/5.27 | 1528 · 336 | 1.5/6.31 · 2.75/6.64 | 8,23 / 8,12 |
| image18 | **OK con residui** | 1.25/4.25 · 0.5/5.75 | 1427 · 751 | 2.0/4.07 · 2.0/6.41 | 8,14 / 8,00 |

## Cluster fuori limite (sorgente, maschera)
- image17: o→r 1020 px max 6,6 @(571,121) (fascio spalla di Sviluppo, riga Davanti); 383 px max 4,5 @(518,68); 58 px 3,5 @(579,71). r→o: (330,304) 5,3 px; (191,73) 4,4 px; (282,432) 5,0 px; (583,557) 2,5 px.
- image18: o→r 411 px 2,8 @(531,155); 321 px 4,2 @(476,182); 238 px 4,2 @(590,367); 168 px 4,0 @(453,195); 98 px 3,0 @(597,191). r→o: (200,397) 5,8 px; (503,463) 5,6 px; (320,395) 5,2 px; (318,188) 5,1 px; (289,65) 5,0 px.
Tutti localizzati su fasci della colonna «Sviluppo»; le colonne «Aliquote» (disegno con frecce e quote) sono entro 3 px.

## Verdetto a vista (render 700 px e ritagli)
- **Migliorato**: punte di freccia ora piene e riconoscibili in entrambe; aste presenti (anche «→6» del Colletto); «1,5» non più in grassetto; spuri sulle lettere di «Colletto» tolti; colore/inchiostro ora uguale all'originale (differenza −1,3% e −1,7%); quote e testi nello stesso posto (spostamento ≤2 px).
- **Residui (non bloccanti)**: (1) colonna «Sviluppo»: il tratteggio obliquo della spalla di image17 e le tacche a trattini sull'orlo della manica di image18 sono rese come linee parallele/chiazze; (2) piccoli **blocchi neri** più spessi dell'originale sul lato sinistro del davanti di image17 (≈(225,150) e (225,325) a 700 px) e sull'orlo/centro della manica di image18 e sul colmo (grumo scuro al vertice della manica); (3) in image17 il «1,5» della Mascherina è un po' più grande dell'originale; (4) in image18 sotto la manica gli «↓5» a destra hanno l'asta tratteggiata/a puntini (tre piccole frecce); (5) segmenti dei fasci spezzettati (a 700 px quasi invisibile).
- Nessuna linea mancante o in più di rilievo, nessuna scritta sbagliata, nessuno scarto >3 px su tratti estesi fuori dai fasci «Sviluppo» (dove max 6,6 px su pochi tratti).

## Non verificato nel giro 4
- Ogni cifra di image17/18 una per una (confrontate le righe viste a 700 px: valori coincidenti; non ho letto ogni quota a 4x).
- La classificazione retta/curva (euristica).
