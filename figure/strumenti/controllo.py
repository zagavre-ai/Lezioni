#!/usr/bin/env python3
"""scrive figN_controllo.md: misure automatiche + scritte; la parte 'Difetti' si aggiorna dopo il controllo separato."""
import sys, json, re, importlib.util, os
n = sys.argv[1]; SC = '/tmp/claude-0/s/751120197615/scratchpad/'
spec = importlib.util.spec_from_file_location('cfg', 'cfg%s.py' % n); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
cfg = [c for c in m.CFGS if str(c['n']) == n][0]
r = json.load(open(SC + 'c%s_cmp.json' % n))
svg = open('../fig%s.svg' % n).read()
sizes = sorted({round(float(x), 2) for x in re.findall(r'<text[^>]*font-size="([\d.]+)"', svg)})
a, b = r['orig_to_svg'], r['svg_to_orig']
rat = r['colori_svg']['inchiostro'] / max(r['colori_orig']['inchiostro'], 1)
txt = []
for t in cfg.get('text', []):
    txt += t['s'] if isinstance(t['s'], list) else [t['s']]
note = ''
fn = '../fig%s_note.md' % n
if os.path.exists(fn): note = open(fn).read()
out = f"""# Figura {n} · controllo

Metodo: SVG ricavato dai pixel dell'originale (`image{n}.png` del pptx): riempimenti = poligoni di colore piatto, linee = tracciati dello scheletro con spessore e colore misurati sull'inchiostro (uno spessore per ogni tratto), tratteggi = segmenti veri, punti = cerchi, scritte = `<text>` Figtree (incorporato) posizionate sul riquadro della scritta originale. viewBox = dimensioni intere dell'originale ({re.search(r'viewBox="0 0 (\d+) (\d+)"', svg).group(1)}×{re.search(r'viewBox="0 0 (\d+) (\d+)"', svg).group(2)}). Nessun `<image>`, nessuna scritta tracciata, niente potrace.

## Misure (rasterizzazione a 4×, scritte escluse, px dell'originale)
| direzione | media | p95 | p99 | max | % >1,5 px | % >2 px |
|---|---|---|---|---|---|---|
| originale → disegno | {a['media']} | {a['p95']} | {a['p99']} | {a['max']} | {a['oltre15']} | {a['oltre2']} |
| disegno → originale | {b['media']} | {b['p95']} | {b['p99']} | {b['max']} | {b['oltre15']} | {b['oltre2']} |

Rapporto inchiostro disegno/originale: {rat:.2f}.

## Scritte (testo esatto, Figtree; dimensioni font nel viewBox: {', '.join(map(str, sizes))} px)
""" + '\n'.join('- ' + t for t in txt) + "\n" + note
open('../fig%s_controllo.md' % n, 'w').write(out)
print(out[:200])
