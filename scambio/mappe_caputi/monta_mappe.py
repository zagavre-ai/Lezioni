#!/usr/bin/env python3
"""Orchestratore: inserisce le mappe in una lezione gia' consegnata.
uso: monta_mappe.py L01|L02 FASE [--prova]
FASI: scene   (genera le scene video dalle voci Kore in vox/ oppure stimate con --prova)
      parti   (inserisce le scene nelle Parti, ricodifica le sole Parti toccate, timeline, vtt, scheda, sha256 e pezzi da 90 MB)
      pdf     (PDF delle mappe)
Cartelle: lavoro in $LAV (default /tmp/claude-0/s/929858897435/scratchpad/lav)."""
import json, os, sys, subprocess, glob, shutil
QUI = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.abspath(os.path.join(QUI, '..', '..'))
SP = '/tmp/claude-0/s/929858897435/scratchpad'; LAV = os.environ.get('LAV', SP + '/lav')
T = os.path.join(REPO, 'kit', 'tools_mappe_albero')
CFG = {
 'L01': dict(tag='moda-laboratori-III-IV-lez01', nome='Laboratori_Lez1_Parte%d_1080p', titolo='Modellistica', vtt='Laboratori_Lez1_Parte%d.vtt', quiz='quiz_argomenti.json', disp='Dispensa_Laboratori_Parte1_A4.pdf', materia='Laboratori tecnologici ed esercitazioni',
   parti={1: [('L01_M1', 'P1', 'MAPPA1'), ('L01_M2', 'P2', 'MAPPA2'), ('L01_M3', 'P4', 'MAPPA3')],
          2: [('L01_P1', 'T7', 'MAPPE_RIEPILOGO'), ('L01_M4', 'P7', 'MAPPA4'), ('L01_M5', 'P9', 'MAPPA5'), ('L01_F', 'VER', 'MAPPA_FINALE')]}),
 'L02': dict(tag='moda-laboratori-III-IV-lez02', nome='Laboratori_Lez2_Parte%d_1080p', titolo='Sartoria', vtt='Laboratori_Lez2_Parte%d.vtt', quiz='quiz_Parte%d.json', disp='Slide_Laboratori_Lez2_Parte1_A4.pdf', materia='Laboratori tecnologici ed esercitazioni',
   parti={1: [('L02_M1', 'P3', 'MAPPA1'), ('L02_M2', 'P5', 'MAPPA2')],
          2: [('L02_P1', 'T7', 'MAPPE_RIEPILOGO'), ('L02_M3', 'P8', 'MAPPA3'), ('L02_M4', 'P9', 'MAPPA4'), ('L02_M5', 'P10', 'MAPPA5'), ('L02_F', 'VER', 'MAPPA_FINALE')]}),
}
NOMI_VOCE = json.load(open(os.path.join(QUI, 'nomi_voci.json'))) if os.path.exists(os.path.join(QUI, 'nomi_voci.json')) else None
sys.path.insert(0, QUI); import testi_voci as TV
def sh(c, **k): print('+', ' '.join(map(str, c))[:200], flush=True); return subprocess.run(c, check=True, **k)
def main():
    lez, fase = sys.argv[1], sys.argv[2]; prova = '--prova' in sys.argv; C = CFG[lez]
    W = os.path.join(LAV, lez); os.makedirs(W, exist_ok=True)
    rev = '%s/rev-%s/revisione-%s' % (SP, 'lez' + lez[-2:], C['tag'])
    vox = '%s/voci-lez%s/scambio/%s/vox' % (SP, lez[-2:], C['tag'])
    if fase == 'scene':
        for p, lst in C['parti'].items():
            for chiave, prima, nome in lst:
                out = '%s/%s.mkv' % (W, chiave)
                cmd = [sys.executable, T + '/scena_mappa.py', QUI + '/json/%s.json' % chiave, out, '--segmenti', QUI + '/segmenti.json', '--chiave', chiave]
                if chiave.endswith('_P1'): cmd.append('--riepilogo')
                if not prova:
                    wav = '%s/%s.wav' % (vox, TV.NOMI[chiave])
                    if not os.path.exists(wav): print('MANCA LA VOCE', wav); continue
                    cmd += ['--voce', wav]
                else: cmd.append('--prova')
                sh(cmd)
    elif fase == 'parti':
        for p, lst in C['parti'].items():
            nome = C['nome'] % p
            mp4 = '%s/%s.mp4' % (W, 'orig_P%d' % p)
            if not os.path.exists(mp4):
                parti = sorted(glob.glob('%s/%s.mp4.parte_*' % (rev, nome)))
                with open(mp4, 'wb') as o:
                    for q in parti: o.write(open(q, 'rb').read())
            piano = dict(nome_uscita=nome, nome_timeline='timeline_Parte%d.json' % p, vtt='%s/%s' % (rev, C['vtt'] % p),
                         inserti=[dict(prima_di=pr, scena='%s/%s.mkv' % (W, ch), nome=nm) for ch, pr, nm in lst if os.path.exists('%s/%s.mkv' % (W, ch))])
            json.dump(piano, open('%s/piano_P%d.json' % (W, p), 'w'), indent=1)
            sh([sys.executable, T + '/inserisci.py', mp4, '%s/timeline_Parte%d.json' % (rev, p), '%s/piano_P%d.json' % (W, p), '%s/out_P%d' % (W, p)])
    elif fase == 'pdf':
        maps = [QUI + '/json/%s_M%d.json' % (lez, i) for i in range(1, 6)]
        sh([sys.executable, T + '/pdf_mappe.py', '%s/%s' % (rev, C['disp']), C['materia'], '%s/Mappe_%s.pdf' % (W, C['titolo'])] + maps)
if __name__ == '__main__': main()
