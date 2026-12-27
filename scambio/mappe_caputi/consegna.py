#!/usr/bin/env python3
"""consegna.py L01|L02 : prepara i file sul clone del ramo revisione-<tag> (scheda, sha256, pezzi da 90 MB, vtt, timeline, fogli, PDF mappe)."""
import sys, os, json, glob, shutil, subprocess, hashlib
QUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, QUI)
import monta_mappe as MM
lez = sys.argv[1]; C = MM.CFG[lez]; W = os.path.join(MM.LAV, lez)
rev = '%s/rev-lez%s/revisione-%s' % (MM.SP, lez[-2:], C['tag'])
for p in C['parti']:
    nome = C['nome'] % p; o = '%s/out_P%d' % (W, p)
    for q in glob.glob('%s/%s.mp4.parte_*' % (rev, nome)): os.remove(q)
    mp4 = '%s/%s.mp4' % (o, nome)
    h = hashlib.sha256(open(mp4, 'rb').read()).hexdigest()
    open('%s/%s.mp4.sha256' % (rev, nome), 'w').write('%s  %s.mp4\n' % (h, nome))
    subprocess.run(['split', '-b', '90M', '-d', '-a', '2', mp4, '%s/%s.mp4.parte_' % (rev, nome)], check=True)
    for f in ('timeline_Parte%d.json' % p,): shutil.copy('%s/%s' % (o, f), rev)
    shutil.copy('%s/%s' % (o, C['vtt'] % p), rev)
    for f in glob.glob('%s/foglio_fotogrammi_*.jpg' % o) + glob.glob('%s/controllo_rapido_*.json' % o): shutil.copy(f, rev)
    q = C['quiz'] % p if '%' in C['quiz'] else C['quiz']
    subprocess.run([sys.executable, MM.REPO + '/kit/tools/scheda_da_timeline.py', mp4, '%s/timeline_Parte%d.json' % (rev, p), '%s/%s' % (rev, q), '%s · Parte %d' % (C['titolo'], p), '%s/scheda_pubblicazione_Parte%d.json' % (rev, p), C['materia']], check=True)
shutil.copy('%s/Mappe_%s.pdf' % (W, C['titolo']), rev)
print('pronto', rev)
