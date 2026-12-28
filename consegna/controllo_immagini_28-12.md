# Controllo proporzioni immagini · 28/12 · Economia Lez. 3

Metodo: campionamento a 0,5 fotogrammi/s dei video consegnati (sha256 verificato dopo la ricomposizione dei pezzi), abbinamento di ogni acquerello originale (`scambio/<tag>/img/*.png` sul ramo voci, tutti 1376×768, L/A = 1,792) ai fotogrammi con feature SIFT e stima affine (RANSAC, almeno 15 inlier): il rapporto fra le scale orizzontale e verticale misura lo stiramento. Validato sul video di Economia 5, dove segnala correttamente la copertina stirata (scarto +65%). Tolleranza: 3%.

Video controllati: Parte1/2 (v1)

| Immagine | Parte (file) | L/A originale | L/A nel video | Scarto % | fotogrammi | t (s) | inlier max | Esito |
|---|---|---|---|---|---|---|---|---|
| IMG_boutique_borse | Economia_Lez3_Parte2_1080p | 1,792 | 1.793 | +0.05 | 22 | 568–612 | 297 | OK |
| IMG_confronto | Economia_Lez3_Parte1_1080p | 1,792 | 1.792 | +0.03 | 23 | 1050–1094 | 108 | OK |
| IMG_copertina | Economia_Lez3_Parte1_1080p | 1,792 | 1.792 | +0.04 | 9 | 16–32 | 177 | OK |
| IMG_vintage | Economia_Lez3_Parte1_1080p | 1,792 | 1.793 | +0.06 | 17 | 1952–1984 | 339 | OK |

**Esito: 4 comparse di immagini controllate, 0 deformate (scarto > 3%). Video non toccato.**

- **Non deformate, ma assenti**: IMG_vetrina e IMG_macroambiente (originali presenti sul ramo voci, esito OK) non compaiono in nessun fotogramma campionato delle due Parti (il RAPPORTO_REVISIONE.md della consegna dichiara già che gli approfondimenti 6 e 7 sono senza immagine per l'errore 503 di allora). Non è un difetto di proporzioni, quindi non si tocca il video; lo segnalo alla master (B2 lo classifica MIGLIORIA).

Non verificato: la copertura è quella del campionamento a 0,5 fotogrammi/s (scene più brevi di 2 s non campionate); l'abbinamento è per contenuto, non guarda il taglio (contain/bordi) ma solo la proporzione; nessun controllo di nitidezza.
