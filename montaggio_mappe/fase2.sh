#!/bin/bash
# FASE 2 (quando le voci MAPPA_*.wav sono su origin/voci-<tag>): monta, controlla, prepara la consegna nel worktree. NON fa il push.
# Uso: fase2.sh CARTELLA_LAVORO     (serve: ffmpeg, tesseract, sherpa-onnx, modello in $TELESIO_ASR, chromium)
# Dura 15-25 minuti: lanciarlo in background con log. TELESIO_ASR=/tmp/claude-0/s/556126774209/scratchpad/asr (modello già scaricato)
set -euo pipefail
Q="$(cd "$(dirname "$0")" && pwd)"; R="$(dirname "$Q")"; L="$(realpath "$1")"; T=moda-tecnologie-III-lez07; C="$R/revisione/$T"; K="$R/kit/tools"
git -C "$R" fetch -q origin "voci-$T"; rm -rf "$L/vox"; mkdir -p "$L/vox"
for n in 1 2 3 4 5 SPG FIN; do git -C "$R" show "origin/voci-$T:scambio/$T/vox/MAPPA_$n.wav" > "$L/vox/MAPPA_$n.wav" || { echo "MANCA MAPPA_$n: mi fermo"; exit 3; }; done
python3 "$Q/inserisci.py" --vox "$L/vox" --lavoro "$L" --solo_voci   # controlla somiglianza >= 0,9 e coda < 0,03 (LAVORO/controllo_voci_12.json)
python3 "$Q/inserisci.py" --vox "$L/vox" --lavoro "$L"
F="$L/finale"
python3 "$Q/verifica_innesto.py" "$L/P1.mp4" "$F/Tecnologie_Lez7_Parte1_1080p_v2.mp4" "$C/timeline_Parte1.json" "$F/timeline_Parte1_v2.json" | tee "$F/innesto1.txt" | tail -1
python3 "$Q/verifica_innesto.py" "$L/P2.mp4" "$F/Tecnologie_Lez7_Parte2_1080p_v3.mp4" "$C/timeline_Parte2_v2.json" "$F/timeline_Parte2_v3.json" | tee "$F/innesto2.txt" | tail -1
for v in "$F"/*.mp4; do python3 -W ignore "$K/controllo_rapido.py" "$v" "Nobilitazione, Parte II" "$F" | grep -E 'ESITO|LUFS|picco|ERRORI' ; done
mkdir -p /home/claude/v5/snd; cp "$R/kit/suoni/quiz.wav" /home/claude/v5/snd/   # percorso fisso dentro controllo_jingle.py
python3 "$K/controllo_jingle.py" "$F/Tecnologie_Lez7_Parte1_1080p_v2.mp4" "$F/timeline_Parte1_v2.json" || true
python3 "$K/controllo_jingle.py" "$F/Tecnologie_Lez7_Parte2_1080p_v3.mp4" "$F/timeline_Parte2_v3.json" || true
python3 "$Q/pdf_mappe.py" "$F/Mappe_Tecnologie_Lez7_A4.pdf"
echo "GUARDA i fogli dei fotogrammi in $F, poi: consegna.sh $L"
