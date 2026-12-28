#!/usr/bin/env python3
"""Consegna di una lezione dopo l'inserimento delle mappe e dei compiti.
uso: python3 consegna.py N [--push]
Rigenera vtt, timeline, scheda sul video nuovo; spezza il video; PDF mappe; compiti.json; rapporto; commit su revisione-<tag> (senza checkout)."""
import json, os, re, sys, glob, subprocess, hashlib, tempfile, shutil, importlib.util
N = sys.argv[1]; PUSH = '--push' in sys.argv
T = f'alb-cucina-III-IV-lez0{N}'; L = '/home/user/lavoro'; W = f'{L}/lez0{N}'; R = '/home/user/Lezioni'; S = f'{R}/strumenti_mappe'
spec = importlib.util.spec_from_file_location('ins', f'{S}/inserisci_mappa.py'); ins = importlib.util.module_from_spec(spec); spec.loader.exec_module(ins)
TT = 0.4; LEAD = 1.0
CFG = {
 '2': dict(dir='consegna_alb-cucina-III-IV-lez02', mat='Laboratorio dei servizi enogastronomici · Settore Cucina', titolo='Prodotti ittici', sep='.parte_', quiz={1: 'quiz_argomenti.json', 2: 'quiz_argomenti.json'},
           vid={1: 'Cucina_Lez2_Parte1_1080p.mp4', 2: 'Cucina_Lez2_Parte2_1080p.mp4'}, vtt={1: 'Cucina_Lez2_Parte1.vtt', 2: 'Cucina_Lez2_Parte2.vtt'}, disp={1: 'Dispensa_P1.pdf'}, sha='SHA256SUMS.txt', ultima=2),
 '3': dict(dir='consegna/alb-cucina-III-IV-lez03', mat='Laboratori dei servizi enogastronomici · settore cucina', titolo='Pasticceria', sep='.part', quiz={1: 'quiz_argomenti_Parte1.json', 2: 'quiz_argomenti_Parte2.json'},
           vid={1: 'Cucina_Lez3_Parte1_1080p.mp4', 2: 'Cucina_Lez3_Parte2_1080p.mp4'}, vtt={1: 'Cucina_Lez3_Parte1.vtt', 2: 'Cucina_Lez3_Parte2.vtt'}, disp={1: 'Dispensa_Pasticceria.pdf'}, sha=None, ultima=2),
 '4': dict(dir='', mat='Laboratorio dei servizi enogastronomici · Settore cucina', titolo='Gastronomia internazionale', sep='.parte_', quiz={1: 'Cucina_Lez4_Parte1_quiz_argomenti.json'},
           vid={1: 'Cucina_Lez4_Parte1_1080p.mp4'}, vtt={1: 'Cucina_Lez4_Parte1.vtt'}, disp={1: 'Cucina_Lez4_Parte1_dispensa.pdf'}, sha=None, ultima=1),
 '5': dict(dir='', mat='Laboratorio dei servizi enogastronomici - Settore Cucina', titolo='Made in Italy', sep='.parte_', quiz={1: 'quiz_argomenti.json'},
           vid={1: 'Laboratorio_enogastronomico_cucina_Lez5_Parte1_1080p.mp4'}, vtt={1: 'Laboratorio_enogastronomico_cucina_Lez5_Parte1_1080p.vtt'}, disp={1: 'Laboratorio_enogastronomico_cucina_Lez5_Parte1_dispensa.pdf'}, sha=None, ultima=1),
}[N]
D = CFG['dir']; rev = f'{W}/rev/{D}' if D else f'{W}/rev'
def p(*a): return os.path.join(*[x for x in a if x])
def g(*a, env=None, inp=None):
    r = subprocess.run(['git', *a], cwd=R, capture_output=True, text=True, env=env, input=inp)
    if r.returncode: raise SystemExit(f'git {a}: {r.stderr[-400:]}')
    return r.stdout.strip()
def ts(t): t = max(0, t); return '%02d:%02d:%06.3f' % (t // 3600, (t % 3600) // 60, t % 60)
def pts(s): h, m, x = s.split(':'); return int(h) * 3600 + int(m) * 60 + float(x)
def chunk(txt, n=80):
    parole = txt.split(); out = []; cur = ''
    for w in parole:
        if len(cur) + len(w) + 1 > n and cur: out.append(cur); cur = w
        else: cur = (cur + ' ' + w).strip()
    if cur: out.append(cur)
    return out
def cues_testo(testo, a, b):
    ch = chunk(testo); tot = sum(len(c) for c in ch); t = a; out = []
    for c in ch:
        d = (b - a) * len(c) / tot; out.append((t, t + d - 0.02, c)); t += d
    return out

files = {}   # percorso nel ramo -> file locale (o None = da rimuovere)
rep = []
for part, vname in CFG['vid'].items():
    pj = json.load(open(f'{W}/piano_P{part}.json')) if os.path.exists(f'{W}/piano_P{part}.json') else {'inserti': []}
    vnew = f'{W}/out/{vname}'; vold = f'{W}/P{part}.mp4'
    Dold = ins.dur(vold); Dnew = ins.dur(vnew)
    # punti di taglio veri (dalla dissolvenza) nel video originale
    pts_ = []
    for i in sorted(pj['inserti'], key=lambda x: x['taglio_s']):
        s0, s1 = ins.trova_dissolvenza(vold, i['taglio_s']); Dv = ins.dur(i['voce']); scena = LEAD + Dv + i.get('coda_s', 4.0)
        pts_.append(dict(s0=s0, s1=s1, scena=scena, inizi=i['inizi_box'], mappa=i['mappa'], voce=i['voce']))
    def shift(t):  # tempo originale -> tempo nel video nuovo
        sh = 0.0
        for q in pts_:
            if t >= q['s0'] - 1e-6: sh += q['scena'] - 2 * TT
        return t + sh
    coda = pj.get('coda_mp4'); dc = ins.dur(coda) if coda else 0
    tot_att = Dold + sum(q['scena'] - 2 * TT for q in pts_) + ((dc - TT) if coda else 0)
    assert abs(tot_att - Dnew) < 0.3, f'Parte {part}: durata {Dnew} attesa {tot_att}'
    # --- vtt
    src = open(f'{rev}/{CFG["vtt"][part]}', encoding='utf-8').read()
    blocchi = []
    for b in src.split('\n\n')[1:]:
        r = b.strip().split('\n')
        if len(r) >= 2 and '-->' in r[0]:
            a, c = r[0].split(' --> '); blocchi.append((shift(pts(a)), shift(pts(c)), '\n'.join(r[1:])))
        elif len(r) >= 3 and '-->' in r[1]:
            a, c = r[1].split(' --> '); blocchi.append((shift(pts(a)), shift(pts(c)), '\n'.join(r[2:])))
    mapcues = []
    for k, q in enumerate(pts_):
        base = shift(q['s0']) - 2 * TT + q['scena'] - q['scena'] if False else (shift(q['s0']) - (q['scena'] - 2 * TT)) - TT  # inizio scena nel video nuovo
        j = json.load(open(next(x for x in (f"{q['mappa']}/../mappa.json", f"{q['mappa']}.json", f"{q['mappa']}/mappa.json", f"{os.path.dirname(q['mappa'])}/{os.path.basename(q['mappa']).replace('uscita_','mappa_')}.json") if os.path.exists(x))))
        passi = {}
        for b in j['box']: passi.setdefault(b.get('ordine', 0), []).append(b.get('voce', ''))
        Dv = ins.dur(q['voce'])
        for idx, o in enumerate(sorted(passi)):
            a = base + LEAD + q['inizi'][idx]; e = base + LEAD + (q['inizi'][idx + 1] if idx + 1 < len(q['inizi']) else Dv)
            blocchi += [(x, y, t) for x, y, t in cues_testo(' '.join(passi[o]).strip(), a, e - 0.05) if t]
        q['inizio_scena'] = base; mapcues.append(base)
    if coda:
        tc = json.load(open(f'{os.path.dirname(coda)}/lavc/tempi.json')); cj = json.load(open(f'{L}/compiti/lez0{N}_compiti.json'))['esercizi']
        base = Dnew - dc; t0 = base + 3.5
        ini = tc['inizi_compiti_nella_voce']
        for i, e in enumerate(cj):
            a = t0 + ini[i]; b = t0 + (ini[i + 1] if i + 1 < len(ini) else ini[-1] + 8) - 0.05
            blocchi += [(x, y, t) for x, y, t in cues_testo(e['testo'], a, b)]
        blocchi += cues_testo('Svolgi i compiti qui sotto e premi Consegna: arrivano al docente nel tuo quaderno dei compiti', t0 + ini[-1], Dnew - 0.2)
    blocchi.sort(key=lambda x: x[0])
    with open(f'{W}/out/{CFG["vtt"][part]}', 'w', encoding='utf-8') as f:
        f.write('WEBVTT\n\n')
        for a, c, t in blocchi: f.write(f'{ts(a)} --> {ts(c)}\n{t}\n\n')
    files[p(D, CFG['vtt'][part])] = f'{W}/out/{CFG["vtt"][part]}'
    # --- timeline e scheda
    tl_name = f'timeline_Parte{part}.json'; tl = json.load(open(f'{rev}/{tl_name}'))
    new = [[n, round(shift(t), 3), l] for n, t, l in tl]
    for k, q in enumerate(pts_): new.append([f'MAP{k + 1}', round(q['inizio_scena'], 3), round(q['scena'], 3)])
    if coda: new.append(['COMPITI', round(Dnew - dc, 3), round(dc, 3)])
    if coda:  # la sigla finale non può cadere dentro i compiti: se la timeline vecchia la sfasa, la si riporta prima dell'intro (verificato sui fotogrammi)
        for e in new:
            if e[0] in ('SF', 'SIGF', 'SIGFIN', 'FINE') and e[1] + e[2] > Dnew - dc + 0.01: e[1] = round(Dnew - dc - e[2] + 0.4, 3)
    new.sort(key=lambda x: x[1]); json.dump(new, open(f'{W}/out/{tl_name}', 'w'))
    files[p(D, tl_name)] = f'{W}/out/{tl_name}'
    sch = json.load(open(f'{rev}/scheda_pubblicazione_Parte{part}.json'))
    subprocess.run(['python3', f'{R}/kit/tools/scheda_da_timeline.py', vnew, f'{W}/out/{tl_name}', f'{rev}/{CFG["quiz"][part]}', sch['titolo'], f'{W}/out/scheda_pubblicazione_Parte{part}.json', sch['materia']], capture_output=True, text=True, check=True)
    files[p(D, f'scheda_pubblicazione_Parte{part}.json')] = f'{W}/out/scheda_pubblicazione_Parte{part}.json'
    # --- foglio e json del controllo rapido
    stem = os.path.splitext(vname)[0]
    for nm in (f'foglio_fotogrammi_{stem}.jpg', f'controllo_rapido_{stem}.json'):
        files[p(D, nm)] = f'{W}/out/{nm}'
        assert os.path.exists(f'{W}/out/{nm}'), nm
    esito = json.load(open(f'{W}/out/controllo_rapido_{stem}.json')).get('ESITO')
    rep.append((part, vname, round(Dold, 1), round(Dnew, 1), len(pts_), bool(coda), esito))
    # --- video a pezzi da 90 MB + sha256
    pezzi = f'{W}/out/pezzi{part}'; shutil.rmtree(pezzi, ignore_errors=True); os.makedirs(pezzi)
    pre = f'{pezzi}/{vname}{CFG["sep"]}'
    subprocess.run(['split', '-b', '90M', '-d', '-a', '2', vnew, pre], check=True)
    for old in subprocess.run(['git', 'ls-tree', '-r', '--name-only', f'origin/revisione-{T}'], cwd=R, capture_output=True, text=True).stdout.split('\n'):
        if os.path.basename(old).startswith(vname + '.') and not old.endswith(('.sha256', '.vtt')) or (old.endswith(f'{vname}.sha256')): files[old] = None
    for f in sorted(glob.glob(pre + '*')):
        nm = os.path.basename(f)
        if CFG['sep'] == '.part': nm = re.sub(r'\.part(\d+)$', r'.part\1', nm)
        files[p(D, nm)] = f
    h = hashlib.sha256(open(vnew, 'rb').read()).hexdigest()
    if CFG['sha']:
        shaf = f'{W}/out/{CFG["sha"]}'
        old = [l for l in (open(shaf).read() if os.path.exists(shaf) and part != min(CFG['vid']) else g('show', f'origin/revisione-{T}:{p(D, CFG["sha"])}')).split('\n') if l.strip()]
        keep = [l for l in old if vname not in l]
        # righe dei pezzi e del file intero
        for f in sorted(glob.glob(pre + '*')): keep.append(f'{hashlib.sha256(open(f, "rb").read()).hexdigest()}  {os.path.basename(f)}')
        keep.append(f'{h}  {vname}'); open(shaf, 'w').write('\n'.join(keep) + '\n'); files[p(D, CFG['sha'])] = shaf
    else:
        shaf = f'{W}/out/{vname}.sha256'; open(shaf, 'w').write(f'{h}  {vname}\n'); files[p(D, vname + '.sha256')] = shaf
# --- compiti.json e PDF delle mappe
cj = json.load(open(f'{L}/compiti/{N and "compiti.json"}'))[T]['compiti']
json.dump(cj, open(f'{W}/out/compiti.json', 'w'), ensure_ascii=False, indent=1); files[p(D, 'compiti.json')] = f'{W}/out/compiti.json'
mp = []
for part in CFG['vid']:
    pj = json.load(open(f'{W}/piano_P{part}.json'))
    for i in sorted(pj['inserti'], key=lambda x: x['taglio_s']): mp.append((i['mappa'], i['taglio_s'], part))
# le mappe nel PDF seguono l'ordine della lezione (numero della mappa)
mp.sort(key=lambda x: int(re.search(r'(\d)$', x[0]).group(1)))
pdfs = [f'{m}/mappa_pagina.pdf' for m, _, _ in mp]
pdfname = f'Mappe_{CFG["vid"][1].split("_Lez")[0]}_Lez{N}.pdf'
subprocess.run(['python3', f'{S}/pdf_mappe.py', f'{rev}/{CFG["disp"][1]}', CFG['mat'], f'{W}/out/{pdfname}', *pdfs], check=True, env=dict(os.environ, TITOLO=CFG['titolo']))
files[p(D, pdfname)] = f'{W}/out/{pdfname}'
# --- rapporto
rp = g('show', f'origin/revisione-{T}:{p(D, "RAPPORTO_REVISIONE.md")}')
mis = []
for part, vname, d0, d1, nmap, cc, es in rep:
    cj_ = json.load(open(f'{W}/out/controllo_rapido_{os.path.splitext(vname)[0]}.json'))
    mis.append(f"- Parte {part}: {d0/60:.1f} → {d1/60:.1f} min, {round(d1*30)} fotogrammi attesi, {cj_.get('peso_MB')} MB; mappe inserite {nmap}; compiti {'sì' if cc else 'no'}. **controllo_rapido.py: ESITO {es}**; LUFS {cj_.get('LUFS')}, picco {cj_.get('picco_dBTP')} dBTP; pause mute oltre 2,5 s: {cj_.get('pause_mute') or 'nessuna'}; nome docente nel piè di pagina: {cj_.get('nome_docente_nel_pie_di_pagina') or 'no'}; fasce sulle schede: {cj_.get('schede_con_fasce') or 'no'}; schermate uguali oltre 3 min: {cj_.get('schermate_ferme_oltre_3_min') or 'nessuna'}. Foglio dei fotogrammi e json accanto al video.")
sez = open(f'{W}/rapporto_mappe.md').read().replace('{MISURE}', '\n'.join(mis))
NOTA = "> **Aggiornato il 28/12:** le sezioni «Consegna», «Misure», «Struttura» e «Cose NON verificate» qui sotto sono quelle della consegna precedente (video senza mappe e senza compiti): **le cifre (durate, pesi, LUFS, picchi) e le frasi «mappe assenti» / «compiti assenti» sono superate** dalla sezione «Mappe inserite 27/12» in fondo, che riporta le misure dei video nuovi.\n\n"
open(f'{W}/out/RAPPORTO_REVISIONE.md', 'w').write(NOTA + rp.rstrip() + '\n\n' + sez); files[p(D, 'RAPPORTO_REVISIONE.md')] = f'{W}/out/RAPPORTO_REVISIONE.md'
print('PARTI', rep); print('FILE', len(files), 'da cambiare;', sum(1 for v in files.values() if v is None), 'da rimuovere')
json.dump({k: v for k, v in files.items()}, open(f'{W}/out/_files.json', 'w'), indent=1)
if PUSH:
    g('fetch', '-q', 'origin', f'+revisione-{T}:refs/remotes/origin/revisione-{T}'); head = g('rev-parse', f'origin/revisione-{T}')
    idx = tempfile.mktemp(); env = dict(os.environ, GIT_INDEX_FILE=idx); g('read-tree', head, env=env)
    for path, loc in files.items():
        if loc is None: subprocess.run(['git', 'update-index', '--force-remove', path], cwd=R, env=env, capture_output=True)
        else:
            blob = g('hash-object', '-w', loc); g('update-index', '--add', '--cacheinfo', f'100644,{blob},{path}', env=env)
    tree = g('write-tree', env=env); os.remove(idx)
    msg = f'Mappe inserite e compiti (28/12): {T}\n\nCo-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01W3JdaBTCJZTKqMRoRGPHLe'
    c = g('commit-tree', tree, '-p', head, '-m', msg)
    r = subprocess.run(['git', 'push', 'origin', f'{c}:refs/heads/revisione-{T}'], cwd=R, capture_output=True, text=True); print('push', r.returncode, r.stderr[-300:])
