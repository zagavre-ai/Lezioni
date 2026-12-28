# Controllo proporzioni immagini · 28/12 · Economia Lez. 1

Metodo: campionamento a 0,5 fotogrammi/s dei video consegnati (sha256 verificato dopo la ricomposizione dei pezzi), abbinamento di ogni acquerello originale (`scambio/<tag>/img/*.png` sul ramo voci, tutti 1376×768, L/A = 1,792) ai fotogrammi con feature SIFT e stima affine (RANSAC, almeno 15 inlier): il rapporto fra le scale orizzontale e verticale misura lo stiramento. Validato sul video di Economia 5, dove segnala correttamente la copertina stirata (scarto +65%). Tolleranza: 3%.

Video controllati: Economia_Lez1_Parte1/2_1080p_v2

| Immagine | Parte (file) | L/A originale | L/A nel video | Scarto % | fotogrammi | t (s) | inlier max | Esito |
|---|---|---|---|---|---|---|---|---|
| IMG_A1_maslow_capi | Economia_Lez1_Parte1_1080p_v2 | 1,792 | 1.789 | -0.15 | 21 | 714–754 | 129 | OK |
| IMG_A2_pandora | Economia_Lez1_Parte1_1080p_v2 | 1,792 | 1.789 | -0.18 | 25 | 1322–1370 | 135 | OK |
| IMG_A3_occhiali | Economia_Lez1_Parte1_1080p_v2 | 1,792 | 1.787 | -0.24 | 24 | 1800–1846 | 159 | OK |
| IMG_A5_tessuto | Economia_Lez1_Parte2_1080p_v2 | 1,792 | 1.793 | +0.09 | 21 | 546–586 | 90 | OK |
| IMG_A6_imballaggio | Economia_Lez1_Parte2_1080p_v2 | 1,792 | 1.792 | -0.01 | 24 | 980–1026 | 135 | OK |
| IMG_A7_camicie | Economia_Lez1_Parte2_1080p_v2 | 1,792 | 1.790 | -0.09 | 25 | 546–1698 | 127 | OK |
| IMG_COPERTINA | Economia_Lez1_Parte1_1080p_v2 | 1,792 | 1.797 | +0.27 | 10 | 16–34 | 122 | OK |

**Esito: 7 comparse di immagini controllate, 0 deformate (scarto > 3%). Video non toccato.**

- Nota: nella cartella `img/` della master non esiste IMG_A4 (le immagini sono A1, A2, A3, A5, A6, A7, COPERTINA): nessun originale mancante rispetto a quanto consegnato dalla master.

Non verificato: la copertura è quella del campionamento a 0,5 fotogrammi/s (scene più brevi di 2 s non campionate); l'abbinamento è per contenuto, non guarda il taglio (contain/bordi) ma solo la proporzione; nessun controllo di nitidezza.
