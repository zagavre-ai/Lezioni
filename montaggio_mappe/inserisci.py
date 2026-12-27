#!/usr/bin/env python3
"""Inserisce le mappe della prof nelle due Parti di moda-tecnologie-III-lez06.
  python3 inserisci.py --vox CARTELLA_VOCI --video CARTELLA_CON_I_VIDEO --out USCITA [--parte 1|2] [--solo-scene] [--prova]
CARTELLA_VOCI: MAPPA_1..4.wav, MAPPA_SPIEG.wav, MAPPA_FIN.wav.  --video: Parte1_1080p.mp4 e Parte2_1080p_v2.mp4 ricomposti (cat dei .parte_NN).
--prova: marca l'uscita come PROVA (voci segnaposto), da non consegnare.
Fa: controllo e tempi delle voci (Parakeet, TELESIO_ASR) -> scene -> video ricodificato una volta (x264 veryfast CRF 19, AAC 192k) -> timeline, vtt, scheda.
Il taglio cade sul fotogramma dello stacco fra approfondimento e pillola (salto di luminosita', +-6 fotogrammi dalla timeline), dove l'audio e' muto."""
import argparse, difflib, json, os, re, subprocess, sys, unicodedata, wave
import numpy as np
Q = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(Q); TAG = 'moda-tecnologie-III-lez06'; C = f'{R}/consegna/{TAG}'
sys.path.insert(0, Q); import render_mappa as rm
a = argparse.ArgumentParser(); a.add_argument('--vox', required=True); a.add_argument('--video', required=True); a.add_argument('--out', required=True)
a.add_argument('--parte', type=int); a.add_argument('--solo-scene', action='store_true'); a.add_argument('--prova', action='store_true'); a.add_argument('--originali', default=f'{Q}/originali', help='timeline, vtt e scheda delle versioni consegnate (altra cartella solo per le prove)'); o = a.parse_args(); o.out = os.path.abspath(o.out)
# Parte -> (video consegnato, nome nuovo, [(pezzo prima del quale si inserisce, voce, nome del pezzo nuovo)])
PARTI = {1: ('Parte1_1080p.mp4', 'Tecnologie_Lez6_Parte1_1080p_v2', [('pill0', 'MAPPA_1', 'MAP1'), ('pill3', 'MAPPA_2', 'MAP4')]),
         2: ('Parte2_1080p_v2.mp4', 'Tecnologie_Lez6_Parte2_1080p_v3', [('t4', 'MAPPA_SPIEG', 'spiegmap'), ('pill4', 'MAPPA_3', 'MAP5'), ('pill6', 'MAPPA_4', 'MAP7'), ('verintro', 'MAPPA_FIN', 'mapfin')])}
FPS, SR, W, H = 30, 48000, 1920, 1080; FB = W * H * 3 // 2; SPF = SR // FPS
ATTACCO, FERMA, DISS, SFUMA = 0.9, 4.0, 0.4, 8      # s prima della voce, s di mappa intera, s di dissolvenza ai bordi, fotogrammi fra due riquadri
NAVY = np.concatenate([np.full(W * H, 34, np.uint8), np.full(W * H // 4, 141, np.uint8), np.full(W * H // 4, 122, np.uint8)]).astype(np.float32)  # il blu delle dissolvenze del video consegnato
def run(c, **k): return subprocess.run(c, check=True, **k)
def pcm(f, extra=()):
    r = run(['ffmpeg', '-v', 'error', '-i', f, '-vn', *extra, '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout
    return np.frombuffer(r, np.float32).reshape(-1, 2)
def lufs(f):
    e = run(['ffmpeg', '-v', 'info', '-nostats', '-i', f, '-vn', '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', e)[-1])
def norm(t): return re.findall(r'[a-z0-9]+', unicodedata.normalize('NFD', t.lower()).encode('ascii', 'ignore').decode())
def salva_wav(f, x):
    with wave.open(f, 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x, -1, 1) * 32767).astype('<i2').tobytes())

def voce(nome):
    """voce pulita ai bordi, a -16 LUFS; restituisce (pcm, inizi dei segmenti, esito del confronto)"""
    seg = json.load(open(f'{Q}/segmenti_{nome}.json')); src = f'{o.vox}/{nome}.wav'
    x = pcm(src, ['-af', f'volume={-16.0 - lufs(src):.2f}dB,alimiter=limit=0.72:level=false:latency=true'])
    e = np.sqrt(np.convolve((x ** 2).mean(1), np.ones(480) / 480, 'same')); on = np.where(e > 0.006)[0]
    x = x[max(0, on[0] - int(.06 * SR)):min(len(x), on[-1] + int(.20 * SR))].copy()
    n = int(.03 * SR); g = np.linspace(0, 1, n)[:, None]; x[:n] *= g; x[-n:] *= g[::-1]; coda = float(np.abs(x[-int(.05 * SR):]).max())
    f = f'{o.out}/voce_{nome}.wav'; salva_wav(f, x); dur = len(x) / SR
    esito = dict(voce=nome, durata=round(dur, 2), ampiezza_ultimi_50ms=round(coda, 4))
    tot = sum(len(s['testo']) + 8 for s in seg); c = 0; prop = []
    for s in seg: prop.append(dur * c / tot); c += len(s['testo']) + 8
    j = f'{o.out}/asr_{nome}.json'
    try:
        run([sys.executable, f'{R}/kit/tools/trascrivi.py', f, j[:-5]], stdout=subprocess.DEVNULL)
        P = []      # parole riconosciute [t, parola]
        for s in json.load(open(j)):
            for t, w in s['parole']:
                if w[:1] in ' \u2581' or not P: P.append([t, w])
                else: P[-1][1] += w
        A = []; TA = []
        for t, w in P:
            for k in norm(w): A.append(k); TA.append(t)
        B = []; ini = []
        for s in seg: ini.append(len(B)); B += norm(s['testo'])
        sm = difflib.SequenceMatcher(None, B, A, autojunk=False); T = {}
        for b0, a0, n in sm.get_matching_blocks():
            for i in range(n): T[b0 + i] = TA[a0 + i]
        esito['uguaglianza'] = round(sm.ratio(), 3)
        esito['differenze'] = [(' '.join(B[i1:i2]), ' '.join(A[j1:j2])) for op, i1, i2, j1, j2 in sm.get_opcodes() if op != 'equal']
        if len(T) < len(B) * .6: raise ValueError('trascrizione troppo diversa dal testo')
        kk = sorted(T); inizi = [max(0, float(np.interp(i, kk, [T[k] for k in kk])) - .12) for i in ini]; esito['tempi'] = 'trascrizione'
    except Exception as ex:
        inizi = prop; esito['tempi'] = f'STIMATI dai caratteri ({type(ex).__name__}: {ex})'
    inizi[0] = 0.0
    for i in range(1, len(inizi)): inizi[i] = max(inizi[i], inizi[i - 1] + .3)
    return x, inizi, seg, esito

def yuv(png):
    r = run(['ffmpeg', '-v', 'error', '-i', png, '-f', 'rawvideo', '-pix_fmt', 'yuv420p', '-'], capture_output=True).stdout
    assert len(r) == FB; return np.frombuffer(r, np.uint8).astype(np.float32)
def scena(nome):
    """generatore dei fotogrammi, pcm, segmenti con i tempi, esito"""
    v, inizi, seg, esito = voce(nome); d = f'{o.out}/stati_{nome}'; os.makedirs(d, exist_ok=True)
    N = round((ATTACCO + len(v) / SR + FERMA) * FPS); spec = {}; lav = {}; stati = []       # stati = [(fotogramma, png)]
    unica = nome[6:].isdigit(); vis = []
    primo = seg[0]['mappa']
    def png(m, vis, att, k):
        p = f'{d}/{k}.png'; lav.setdefault(m, []).append((list(vis), list(att), p)); return p
    for m in {s['mappa'] for s in seg}: spec[m] = json.load(open(f'{Q}/spec/MAPPA_{m}.json'))
    tutti = lambda m: [n['id'] for n in spec[m]['nodi']]
    stati.append((0, png(primo, [] if unica else tutti(primo), [], 'inizio')))
    for i, (s, t) in enumerate(zip(seg, inizi)):
        if not s['nodo']: continue
        m = s['mappa']; vis.append(s['nodo'])
        stati.append((round((ATTACCO + t) * FPS), png(m, vis if unica else tutti(m), [s['nodo']], f'{i:02d}_{m}{s["nodo"]}')))
    m = seg[-1]['mappa']; stati.append((round((ATTACCO + len(v) / SR) * FPS), png(m, tutti(m), [], 'intera')))
    for m, L in lav.items(): rm.stati(spec[m], L)
    # audio: jingle di transizione, voce, tappeto leggerissimo sotto la mappa ferma (nessuna pausa muta)
    x = np.zeros((N * SPF, 2), np.float32); tr = pcm(f'{R}/kit/suoni/trans.wav'); x[:len(tr)] += tr * 1.6
    i0 = int(ATTACCO * SR); x[i0:i0 + len(v)] += v
    p0 = i0 + len(v) - int(.2 * SR); t = np.arange(len(x) - p0) / SR
    pad = sum(np.sin(2 * np.pi * f * t + i) * (1 + .25 * np.sin(2 * np.pi * (.31 + .07 * i) * t)) for i, f in enumerate((196.0, 246.94, 293.66, 392.0))) * .0085
    env = np.minimum(1, t / .6) * np.minimum(1, np.maximum(0, (t[-1] - t - .15)) / .7); x[p0:] += (pad * env)[:, None].astype(np.float32)
    def fotogrammi():
        cache = {}; prev = cur = yuv(stati[0][1]); k = 0; nf = round(DISS * FPS); dal = -99; fermo = cur.astype(np.uint8).tobytes()
        for f in range(N):
            if k + 1 < len(stati) and f >= stati[k + 1][0]:
                k += 1; prev, cur = cur, yuv(stati[k][1]); dal = f; fermo = cur.astype(np.uint8).tobytes()
            al = min(1, (f - dal + 1) / SFUMA); b = min(1, f / nf, (N - 1 - f) / nf)
            if al == 1 and b == 1: yield fermo; continue
            y = cur if al == 1 else prev + (cur - prev) * al
            if b < 1: y = NAVY + (y - NAVY) * b
            yield (y + .5).astype(np.uint8).tobytes()
    return dict(nome=nome, N=N, fot=fotogrammi, pcm=x, seg=[(round(ATTACCO + t, 3), s['testo']) for s, t in zip(seg, inizi)], fine_voce=ATTACCO + len(v) / SR, esito=esito)

def stacco(vid, t):
    """fotogramma del cambio di scheda piu' vicino a t"""
    n = round(t * FPS); a0 = n - 7
    b = run(['ffmpeg', '-v', 'error', '-copyts', '-ss', f'{max(0, t - 5):.3f}', '-i', vid, '-vf', f"select='between(t,{(a0 - .5) / FPS:.5f},{(a0 + 14.5) / FPS:.5f})'", '-fps_mode', 'passthrough', '-frames:v', '15',
             '-f', 'rawvideo', '-pix_fmt', 'gray', '-'], capture_output=True).stdout      # fotogrammi scelti dal loro tempo vero: indice esatto
    m = np.frombuffer(b, np.uint8).reshape(15, -1)[:, ::7].astype(np.float32); d = np.abs(np.diff(m, axis=0)).mean(1); k = int(d.argmax())
    assert d[k] > 8, f'nessuno stacco vicino a {t}: {d.round(1)}'; print(f'  stacco {t:.3f} s -> fotogramma {a0 + k + 1} (atteso {n}, salto {d[k]:.0f})', flush=True); return a0 + k + 1

def blocchi(testo, t0, t1):
    """sottotitoli: massimo 2 righe da 44 caratteri"""
    par = testo.split(); B = [[]]
    for w in par:
        if len(' '.join(B[-1] + [w])) > 80: B.append([])
        B[-1].append(w)
    tot = sum(len(' '.join(b)) for b in B); t = t0
    for b in B:
        s = ' '.join(b); d = (t1 - t0) * len(s) / tot
        if len(s) > 42:
            k = min((k for k in range(1, len(b))), key=lambda k: abs(len(' '.join(b[:k])) - len(' '.join(b[k:])))); s = ' '.join(b[:k]) + '\n' + ' '.join(b[k:])
        yield t, t + d, s; t += d
def sec(s): h, m, x = s.split(':'); return int(h) * 3600 + int(m) * 60 + float(x)
def ts(t): t = max(0, t); return '%02d:%02d:%06.3f' % (t // 3600, t % 3600 // 60, t % 60)

def parte(p):
    sorg, nome, ins = PARTI[p]; vid = f'{o.video}/{sorg}'; tl = json.load(open(f'{o.originali}/timeline_Parte{p}.json')); st = {n: t for n, t, _ in tl}
    if o.prova: nome = 'PROVA_' + nome
    S = []; ins = [i for i in ins if i[0] in st]
    for prima, vox, pezzo in ins: s = scena(vox); s.update(prima=prima, pezzo=pezzo); S.append(s); print(json.dumps(s['esito'], ensure_ascii=False), flush=True)
    json.dump([s['esito'] for s in S], open(f'{o.out}/esiti_voci_Parte{p}.json', 'w'), ensure_ascii=False, indent=1)
    if o.solo_scene:
        for s in S: codifica(f'{o.out}/scena_{s["nome"]}.mp4', s['fot'](), s['pcm'])
        return
    for s in S: s['n'] = stacco(vid, st[s['prima']])
    nf = int(run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=nb_frames', '-of', 'csv=p=0', vid], capture_output=True, text=True).stdout)
    au = pcm(vid); au = np.concatenate([au, np.zeros((max(0, nf * SPF - len(au)), 2), np.float32)])[:nf * SPF]; pz = []; da = 0
    for s in S:
        c = round(st[s['prima']] * SR); of = s['n'] * SPF - c      # l'audio si taglia all'istante della timeline, il video sul fotogramma dello stacco (1-2 fotogrammi dopo)
        assert 0 <= of <= 4 * SPF, of; print('  audio al taglio, picco nei 60 ms prima e nei 5 ms dopo:', round(float(np.abs(au[c - SR * 6 // 100:c + SR // 200]).max()), 5), '| scarto video', of // SPF, 'fotogrammi')
        pz += [au[da:c], np.zeros((of, 2), np.float32), s['pcm'][:len(s['pcm']) - of]]; da = c
    pz.append(au[da:]); x = np.concatenate(pz); del au, pz
    def tutto():
        dec = subprocess.Popen(['ffmpeg', '-v', 'error', '-threads', '2', '-i', vid, '-map', '0:v:0', '-f', 'rawvideo', '-pix_fmt', 'yuv420p', '-'], stdout=subprocess.PIPE, bufsize=FB * 2); n = 0; q = {s['n']: s for s in S}
        while True:
            if n in q: yield from q.pop(n)['fot']()
            b = dec.stdout.read(FB)
            if len(b) < FB: break
            yield b; n += 1
        assert n == nf and not q, (n, nf)
    fin = f'{o.out}/{nome}.mp4'; codifica(fin, tutto(), x)
    # timeline, sottotitoli, scheda
    def sposta(t): return t + sum(s['N'] / FPS for s in S if t >= st[s['prima']] - .02)
    T = []; fatti = set()
    for n, t, l in tl:
        for s in S:
            if s['prima'] == n and n not in fatti: s['t0'] = sposta(t) - s['N'] / FPS; T.append([s['pezzo'], round(s['t0'], 3), round(s['N'] / FPS, 3)]); fatti.add(n)
        T.append([n, round(sposta(t), 3), l])
    json.dump(T, open(f'{o.out}/timeline_Parte{p}.json', 'w'), ensure_ascii=False)
    cue = []
    for m in re.finditer(r'(\d\d:\d\d:[\d.]+) --> (\d\d:\d\d:[\d.]+)[^\n]*\n(.*?)(?:\n\n|\Z)', open(f'{o.originali}/Parte{p}.vtt', encoding='utf-8').read(), re.S):
        t0, t1 = sec(m[1]), sec(m[2]); k = sposta(t0) - t0; cue.append((t0 + k, t1 + k, m[3].strip()))
    for s in S:
        L = s['seg'] + [(s['fine_voce'], '')]
        for (t0, x0), (t1, _) in zip(L, L[1:]): cue += list(blocchi(x0, s['t0'] + t0 + .05, s['t0'] + t1))
    cue.sort()
    with open(f'{o.out}/{nome}.vtt', 'w', encoding='utf-8') as f: f.write('WEBVTT\n\n' + ''.join(f'{ts(x)} --> {ts(y)}\n{z}\n\n' for x, y, z in cue))
    tit = json.load(open(f'{o.originali}/scheda_Parte{p}.json'))
    run([sys.executable, f'{R}/kit/tools/scheda_da_timeline.py', fin, f'{o.out}/timeline_Parte{p}.json', f'{C}/quiz_argomenti.json', tit['titolo'], f'{o.out}/scheda_pubblicazione_Parte{p}.json', tit['materia']])
    r = json.loads(run(['ffprobe', '-v', 'error', '-show_entries', 'stream=codec_type,nb_frames,duration', '-of', 'json', fin], capture_output=True, text=True).stdout)['streams']
    att = nf + sum(s['N'] for s in S); print('fotogrammi', r[0]['nb_frames'], 'attesi', att, '| durata v/a', r[0]['duration'], r[1]['duration'], '| MB', round(os.path.getsize(fin) / 1048576)); assert int(r[0]['nb_frames']) == att
    assert abs(T[-1][1] + T[-1][2] - att / FPS) < .3, 'timeline non chiude con il video'
def codifica(f, fot, x):
    w = f + '.wav'; salva_wav(w, x)
    e = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'yuv420p', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', w, '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19',
        '-threads', '2', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-ar', str(SR), '-movflags', '+faststart', f], stdin=subprocess.PIPE)
    for b in fot: e.stdin.write(b)
    e.stdin.close(); assert e.wait() == 0; os.remove(w); print('fatto', f, flush=True)
os.makedirs(o.out, exist_ok=True)
for p in ([o.parte] if o.parte else PARTI): parte(p)
