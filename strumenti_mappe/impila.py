#!/usr/bin/env python3
"""Impagina le mappe: calcola la y di ogni riquadro impilando le colonne dopo aver misurato le altezze.
Uso: python3 impila.py spec.json mappa.json
spec.json = come mappa.json ma con "pile":[{"y0":150,"ids":["a","b"],"gaps":[40]}] e senza y nei box impilati.
Misura facendo girare mappa_bes.js (serve Chromium) e legge controllo.json."""
import json, subprocess, sys, tempfile, os
spec = json.load(open(sys.argv[1]))
qui = os.path.dirname(os.path.abspath(__file__))
for b in spec['box']:
    b.setdefault('y', 0)
tmp = tempfile.mkdtemp()
json.dump(spec, open(tmp + '/m.json', 'w'))
subprocess.run(['node', qui + '/mappa_bes.js', tmp + '/m.json', tmp + '/o'], capture_output=True)
R = json.load(open(tmp + '/o/controllo.json'))['box']
by = {b['id']: b for b in spec['box']}
for p in spec.get('pile', []):
    y = p['y0']
    for i, id_ in enumerate(p['ids']):
        by[id_]['y'] = round(y)
        y += R[id_]['h'] + (p['gaps'][i] if i < len(p['gaps']) else p['gaps'][-1])
    print('pila fine y =', round(y - p['gaps'][-1]))
spec.pop('pile', None)
json.dump(spec, open(sys.argv[2], 'w'), ensure_ascii=False, indent=1)
