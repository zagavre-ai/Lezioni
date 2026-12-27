"""Dopo inserisci.py + controllo_rapido.py OK + foglio guardato: prepara consegna/<tag>/ (nessun push).
uso: python3 consegna.py CARTELLA_USCITA"""
import glob, hashlib, json, os, re, shutil, subprocess, sys
O = sys.argv[1]; Q = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(Q); TAG = 'moda-tecnologie-III-lez06'; C = f'{R}/consegna/{TAG}'
N = {1: 'Tecnologie_Lez6_Parte1_1080p_v2', 2: 'Tecnologie_Lez6_Parte2_1080p_v3'}
sha = lambda f: hashlib.file_digest(open(f, 'rb'), 'sha256').hexdigest()
ck = {p: json.load(open(f'{O}/controllo_rapido_{n}.json')) for p, n in N.items()}
assert all(c['ESITO'] == 'OK' for c in ck.values()), 'controllo rapido non OK'
voci = [e for p in N for e in json.load(open(f'{O}/esiti_voci_Parte{p}.json'))]
for f in glob.glob(f'{C}/video/*') + glob.glob(f'{C}/*1080p*'): os.remove(f)
righe = []
for p, n in N.items():
    v = f'{O}/{n}.mp4'; subprocess.run(['split', '-b', '90M', '-d', '-a', '2', v, f'{C}/video/{n}.mp4.parte_'], check=True); h = sha(v); righe.append(f'{h}  {n}.mp4')
    open(f'{C}/video/{n}.mp4.sha256', 'w').write(''.join(f'{sha(x)}  {os.path.basename(x)}\n' for x in sorted(glob.glob(f'{C}/video/{n}.mp4.parte_*'))))
    shutil.copy(f'{O}/{n}.vtt', C); shutil.copy(f'{O}/controllo_rapido_{n}.json', C); shutil.copy(f'{O}/foglio_fotogrammi_{n}.jpg', C)
    shutil.copy(f'{O}/foglio_mappe_Parte{p}.jpg', C)
    for x in ('timeline', 'scheda_pubblicazione'): shutil.copy(f'{O}/{x}_Parte{p}.json', C)
open(f'{C}/video/sha256_video_interi.txt', 'w').write('\n'.join(righe) + '\n')
subprocess.run([sys.executable, f'{Q}/pdf_mappe.py', f'{C}/Tecnologie_Lez6_mappe.pdf'], check=True)
T = {p: json.load(open(f'{C}/timeline_Parte{p}.json')) for p in N}
mm = lambda t: f'{int(t // 60)}:{t % 60:04.1f}'; pos = {n: f'Parte {p}, {mm(t)} ({l:.1f} s)' for p in N for n, t, l in T[p]}
s = open(f'{Q}/rapporto_mappe.md', encoding='utf-8').read()
for k in ('MAP1', 'MAP4', 'MAP5', 'MAP7', 'spiegmap', 'mapfin'): s = s.replace('{' + k + '}', pos[k])
s = s.replace('{misure}', '\n'.join(f"| {N[p]}.mp4 | {c['durata_min']} min | {c['peso_MB']} MB | {c['LUFS']} LUFS | {c['picco_dBTP']} dBTP | {len(c['pause_mute'])} | {c['ESITO']} |" for p, c in ck.items()))
s = s.replace('{voci}', '\n'.join(f"| {e['voce']} | {e['durata']} s | {e.get('uguaglianza', '—')} | {e['ampiezza_ultimi_50ms']} | {e['tempi']} | {'; '.join(f'«{x}»→«{y}»' for x, y in e.get('differenze', [])) or 'nessuna'} |" for e in voci))
assert not re.search(r'\{\w+\}', s)
r = open(f'{C}/RAPPORTO_REVISIONE.md', encoding='utf-8').read().split('\n## Mappe inserite 27/12')[0]
r = re.sub(r'- \*\*Nessuna mappa\*\*:[^\n]*', '- **Mappe:** le 4 mappe della prof, ritrovate il 27/12, sono ora nel video: vedi «Mappe inserite 27/12» in fondo. Gli argomenti 2, 3 e 6 non hanno una mappa propria (sono coperti dalle mappe messe dopo gli argomenti 4 e 7).', r)
open(f'{C}/RAPPORTO_REVISIONE.md', 'w', encoding='utf-8').write(r.rstrip() + '\n\n' + s); print('consegna pronta in', C)
