#!/bin/bash
# Fase 2, un comando: bash consegna.sh ORIG.mp4 CARTELLA_VOX CARTELLA_OUT [DIR_ASR]   (prepara la cartella di consegna; il push si fa a mano dopo aver guardato il foglio)
set -eo pipefail
Q=$(cd "$(dirname "$0")" && pwd); R=$(dirname "$Q"); N=Tecnologie_Lez8_Parte1_1080p
python3 "$Q/inserisci.py" --video "$1" --vox "$2" --out "$3" --asr "${4:-/tmp/asr}" | tee "$3.log"
grep -q '"ESITO": "OK"' "$3.log" || { echo "CONTROLLO RAPIDO NON OK: non consegnare"; exit 1; }
python3 "$Q/controllo_sincrono.py" "$1" "$R/timeline_Parte1.json" "$3/${N}_v3.mp4" "$3/timeline_Parte1.json" | tee -a "$3.log"
python3 "$Q/pdf_mappe.py" "$R/Tecnologie_Lez8_Mappe.pdf"
rm -f "$R"/${N}_v2.mp4.* "$R"/controllo_rapido_* "$R"/foglio_fotogrammi_*
( cd "$3"; split -b 90M -d -a 2 ${N}_v3.mp4 "$R/${N}_v3.mp4.parte_"; cp ${N}.vtt timeline_Parte1.json scheda_pubblicazione_Parte1.json controllo_rapido_* foglio_fotogrammi_* "$R/"
  cp rapporto_voci.json "$Q/"; sha256sum ${N}_v3.mp4 > "$R/${N}_v3.mp4.sha256" )
( cd "$R"; sha256sum ${N}_v3.mp4.parte_* >> ${N}_v3.mp4.sha256; cat ${N}_v3.mp4.parte_* | sha256sum; head -1 ${N}_v3.mp4.sha256 )
echo "Ora: guarda il foglio, completa i campi <...> del RAPPORTO_REVISIONE.md (testo in montaggio_mappe/RAPPORTO_mappe_bozza.md), commit senza firma, push su revisione-moda-tecnologie-III-lez08."
