# Ripresa lavoro storia-III-lez11 (montaggio con voci segnaposto già verificato: 35,8 min)
Stato 08/12: tutto pronto tranne le 26 voci Kore (ramo voci-storia-III-lez11, scambio/storia-III-lez11/vox/).
Rifare: scaricare video/slide/mappa/xlsx/compiti dalla release storia-III (estrai_da_release.py), poi
work/orig.wav, doc.wav (highpass80, afftdn, volume 9.6 dB, alimiter .80), cam.mp4 (crop=180:135:860:343,scale=412:308).
Voci: copiare in work/vox/, `python3 b/asr_vox.py work/vox/*.wav`, poi `python3 b/asm.py` (poi finale_a_pezzi.py work/lista.txt).
