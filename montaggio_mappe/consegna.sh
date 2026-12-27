#!/bin/bash
# sostituisce nella consegna i file delle Parti rifatte (da lanciare solo dopo ESITO OK e fogli guardati). Il commit e il push si fanno a mano.
set -euo pipefail
Q="$(cd "$(dirname "$0")" && pwd)"; R="$(dirname "$Q")"; F="$(realpath "$1")/finale"; C="$R/revisione/moda-tecnologie-III-lez07"
for j in "$F"/controllo_rapido_*.json; do grep -q '"ESITO": "OK"' "$j" || { echo "NON OK: $j"; exit 3; }; done
[ "$(ls "$F"/controllo_rapido_*.json | wc -l)" = 2 ]
cd "$C"; git rm -q --cached Tecnologie_Lez7_Parte*.mp4.* Tecnologie_Lez7_Parte*.vtt timeline_*.json scheda_pubblicazione_*.json controllo_rapido_*.json foglio_fotogrammi_*.jpg
rm -f Tecnologie_Lez7_Parte*.mp4.* Tecnologie_Lez7_Parte*.vtt timeline_*.json scheda_pubblicazione_*.json controllo_rapido_*.json foglio_fotogrammi_*.jpg
for v in "$F"/*.mp4; do n=$(basename "$v"); (cd "$F"; sha256sum "$n") > "$n.sha256"; split -b 90M -d -a 2 "$v" "$n.parte_"; [ "$(cat "$n".parte_* | sha256sum | cut -d' ' -f1)" = "$(cut -d' ' -f1 "$n.sha256")" ]; done
cp "$F"/*.vtt "$F"/timeline_*.json "$F"/scheda_*.json "$F"/controllo_rapido_*.json "$F"/foglio_*.jpg "$F"/Mappe_*.pdf .
mkdir -p mappe_png; for i in 1 2 3 4 5; do cp "$F/../mappe/x2_$i/mappa_finale.png" "mappe_png/Mappa_$i.png"; done; ls -la
