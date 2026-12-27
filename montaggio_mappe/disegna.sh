#!/bin/bash
# disegna tutte le mappe (passi 1x) e le intere a 2x per il PDF
cd "$(dirname "$0")"; python3 crea_spec.py; O=${1:-/tmp/mappe07}
for i in 1 2 3 4 5; do python3 render_mappa.py spec/mappa_$i.json $O/m$i --passi; python3 render_mappa.py spec/mappa_$i.json $O/x2_$i --2x; done
