#!/bin/bash
# disegna tutte le mappe: ./lancia.sh  (dalla cartella mappe_<TAG>)
cd "$(dirname "$0")"; python3 genera_mappe.py || exit 1
for n in 1 2 3 4 5; do echo "== mappa $n"; node ../strumenti_mappe/mappa_bes.js mappa_$n.json uscita_$n; done
