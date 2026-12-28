# Controllo proporzioni immagini · 28/12 · Economia Lez. 2

Metodo: campionamento a 0,5 fotogrammi/s dei video consegnati (sha256 verificato dopo la ricomposizione dei pezzi), abbinamento di ogni acquerello originale (`scambio/<tag>/img/*.png` sul ramo voci, tutti 1376×768, L/A = 1,792) ai fotogrammi con feature SIFT e stima affine (RANSAC, almeno 15 inlier): il rapporto fra le scale orizzontale e verticale misura lo stiramento. Validato sul video di Economia 5, dove segnala correttamente la copertina stirata (scarto +65%). Tolleranza: 3%.

Video controllati: Parte1 (v1) e Parte2 (v2)

| Immagine | Parte (file) | L/A originale | L/A nel video | Scarto % | fotogrammi | t (s) | inlier max | Esito |
|---|---|---|---|---|---|---|---|---|
| IMG_A1 | Economia_Lez2_Parte1_1080p | 1,792 | 1.794 | +0.14 | 30 | 544–602 | 177 | OK |
| IMG_A1 | Economia_Lez2_Parte2_v2_1080p | 1,792 | 1.793 | +0.07 | 7 | 20–32 | 161 | OK |
| IMG_A2 | Economia_Lez2_Parte1_1080p | 1,792 | 1.794 | +0.12 | 26 | 1180–1230 | 393 | OK |
| IMG_A2 | Economia_Lez2_Parte2_v2_1080p | 1,792 | 1.792 | +0.01 | 7 | 34–46 | 254 | OK |
| IMG_A3 | Economia_Lez2_Parte1_1080p | 1,792 | 1.794 | +0.15 | 27 | 1982–2034 | 257 | OK |
| IMG_A3 | Economia_Lez2_Parte2_v2_1080p | 1,792 | 1.793 | +0.10 | 10 | 48–66 | 117 | OK |
| IMG_A4 | Economia_Lez2_Parte1_1080p | 1,792 | 1.795 | +0.19 | 29 | 2612–2668 | 281 | OK |
| IMG_A4 | Economia_Lez2_Parte2_v2_1080p | 1,792 | 1.790 | -0.07 | 5 | 68–76 | 222 | OK |
| IMG_A5 | Economia_Lez2_Parte1_1080p | 1,792 | 1.792 | +0.02 | 30 | 3176–3234 | 120 | OK |
| IMG_A5 | Economia_Lez2_Parte2_v2_1080p | 1,792 | 1.795 | +0.19 | 7 | 78–90 | 108 | OK |
| IMG_A6 | Economia_Lez2_Parte2_v2_1080p | 1,792 | 1.792 | +0.04 | 27 | 446–498 | 296 | OK |
| IMG_A7 | Economia_Lez2_Parte2_v2_1080p | 1,792 | 1.795 | +0.16 | 24 | 844–890 | 170 | OK |
| IMG_COPERTINA | Economia_Lez2_Parte1_1080p | 1,792 | 1.791 | -0.04 | 17 | 16–48 | 333 | OK |

**Esito: 13 comparse di immagini controllate, 0 deformate (scarto > 3%). Video non toccato.**


Non verificato: la copertura è quella del campionamento a 0,5 fotogrammi/s (scene più brevi di 2 s non campionate); l'abbinamento è per contenuto, non guarda il taglio (contain/bordi) ma solo la proporzione; nessun controllo di nitidezza.
