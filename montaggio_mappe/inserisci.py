#!/usr/bin/env python3
"""Inserisce le mappe nelle Parti già consegnate di moda-tecnologie-III-lez07.
Uso:  inserisci.py --vox CARTELLA_VOCI --lavoro CARTELLA [--parte 1|2] [--prova]
 --prova: usa rumore segnaposto al posto delle voci (SOLO per provare lo script: scrive in LAVORO/PROVA, mai nella consegna).
Video originale: ricomposto da revisione/<tag>/ in LAVORO/P1.mp4 e P2.mp4 (sha256 controllato).
Taglio: 0,4 s prima dell'inizio della scheda che segue (silenzio digitale, ultima schermata del pezzo prima ancora pulita).
Video: i gruppi di fotogrammi (GOP) non toccati sono copiati senza ricodifica; si ricodificano solo le giunzioni e le scene.
Audio: PCM unito al campione, limitatore a 192 kHz, un solo AAC 192k.
"""
import argparse, math, difflib, hashlib, json, os, re, subprocess, sys, unicodedata, glob, shutil
import numpy as np
from PIL import Image
Q = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(Q)
TAG = 'moda-tecnologie-III-lez07'; CONS = f'{ROOT}/revisione/{TAG}'; KIT = f'{ROOT}/kit'
SR = 48000; FPS = 30; SPF = SR // FPS; W, H = 1920, 1080
G_TRANS = 0.693                       # stesso volume del trans.wav già usato nella lezione (misurato)
XF = 12                               # dissolvenza 0,4 s, come tutte quelle della lezione
MATERIA = 'Tecnologie dei materiali e dei processi produttivi e organizzativi della moda'
TITOLO = 'Nobilitazione, Parte II'
PARTI = {
 1: dict(orig='Tecnologie_Lez7_Parte1_1080p.mp4', vtt='Tecnologie_Lez7_Parte1.vtt', tl='timeline_Parte1.json', quiz='quiz_argomenti_Parte1.json',
         nuovo='Tecnologie_Lez7_Parte1_1080p_v2.mp4', nvtt='Tecnologie_Lez7_Parte1_v2.vtt', ntl='timeline_Parte1_v2.json', nsch='scheda_pubblicazione_Parte1_v2.json',
         ins=[('P2', [('MAP2', '1')]), ('P4', [('MAP4', '2')])]),
 2: dict(orig='Tecnologie_Lez7_Parte2_1080p_v2.mp4', vtt='Tecnologie_Lez7_Parte2_v2.vtt', tl='timeline_Parte2_v2.json', quiz='quiz_argomenti_Parte2.json',
         nuovo='Tecnologie_Lez7_Parte2_1080p_v3.mp4', nvtt='Tecnologie_Lez7_Parte2_v3.vtt', ntl='timeline_Parte2_v3.json', nsch='scheda_pubblicazione_Parte2_v3.json',
         ins=[('T6', [('MAPS', 'SPG')]), ('P6', [('MAP6', '3'), ('MAP6b', '4')]), ('P9', [('MAP9', '5')]), ('VER', [('MAPF', 'FIN')])])}
X264 = ['-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-profile:v', 'high', '-pix_fmt', 'yuv420p', '-r', '30', '-video_track_timescale', '15360', '-threads', '2']
def run(c, **k): return subprocess.run(c, check=True, **k)
def pcm(*a): return np.frombuffer(run(['ffmpeg', '-v', 'error', *a, '-vn', '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True).stdout, 'f4').copy()
def lufs(x):
    p = subprocess.run(['ffmpeg', '-v', 'info', '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-i', '-', '-af', 'ebur128=peak=true', '-f', 'null', '-'], input=x.astype('f4').tobytes(), capture_output=True).stderr.decode()
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', p)[-1]), float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS', p)[-1])

# ---------- voci: controllo e tempi dei riquadri ----------
norm = lambda s: re.sub(r'[^a-z0-9]', '', ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if unicodedata.category(c) != 'Mn'))
def parole_asr(wav, base):
    if not os.path.exists(base + '.json') or os.path.getmtime(base + '.json') < os.path.getmtime(wav):
        run([sys.executable, f'{KIT}/tools/trascrivi.py', wav, base], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    out = []
    for s in json.load(open(base + '.json')):
        for t, p in s['parole']:
            if p.startswith(' ') or not out: out.append([t, p])
            else: out[-1][1] += p
    return [(t, norm(p)) for t, p in out if norm(p)]
def tempi(segs, wav, x, base):
    """inizio (s) di ogni segmento: allineamento testo/trascrizione, poi aggancio alla pausa più vicina."""
    P = [(norm(w), i) for i, s in enumerate(segs) for w in re.split(r"[\s'’\-]+", s['testo']) if norm(w)]
    A = parole_asr(wav, base); a = ''.join(w for w, _ in P); b = ''.join(w for _, w in A)
    pos = []; [pos.extend([t] * len(w)) for t, w in A]
    mp = {}
    for m in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks():
        for k in range(m.size): mp[m.a + k] = m.b + k
    ratio = difflib.SequenceMatcher(None, a, b, autojunk=False).ratio()
    # pause (rms < -45 dB, >= 0,12 s)
    n = 480; e = 20 * np.log10(np.sqrt((x[:len(x) // n * n].reshape(-1, n) ** 2).mean(1)) + 1e-7); q = e < -45; fine = []; i = 0
    while i < len(q):
        if q[i]:
            j = i
            while j < len(q) and q[j]: j += 1
            if j - i >= 12 and j < len(q): fine.append(j * n / SR)      # la voce riparte qui
            i = j
        else: i += 1
    car = [sum(len(w) for w, _ in P[:next(k for k, p in enumerate(P) if p[1] == s)]) for s in range(len(segs))]
    T = []; metodo = []
    for s, c in enumerate(car):
        vic = [(k, mp[k]) for k in range(max(0, c - 0), min(len(a), c + 25)) if k in mp]
        if vic:
            k, bb = vic[0]; t = pos[bb]; t -= (k - c) * .07; m = 'asr'
        else: t = c / len(a) * len(x) / SR; m = 'stima'
        z = [f for f in fine if abs(f - t) < .7] if s else [f for f in fine if f < 1.0][:1] or [0.0]
        if z: t = min(z, key=lambda f: abs(f - t)); m += '+pausa'
        T.append(round(float(t), 3)); metodo.append(m)
    for s in range(1, len(T)): assert T[s] > T[s - 1], (wav, 'tempi non crescenti', T)
    return T, metodo, ratio, ' '.join(w for _, w in A)
def prepara_voce(nome, vox, lav, prova):
    segs = json.load(open(f'{Q}/segmenti_MAPPA_{nome}.json')); f = f'{vox}/MAPPA_{nome}.wav'
    if prova:
        rng = np.random.default_rng(1); x = []; T = []
        for s in segs:
            T.append(sum(map(len, x)) / SR); n = int(len(s['testo']) * .066 * SR); x += [rng.normal(0, .08, n) * np.hanning(n) ** .1, np.zeros(int(.35 * SR))]
        x = np.concatenate(x[:-1]).astype('f4'); info = dict(metodo='PROVA')
    else:
        assert os.path.exists(f), f'MANCA LA VOCE {f}: mi fermo'
        x = pcm('-i', f); coda = float(np.abs(x[-int(.05 * SR):]).max())
        T, m, ratio, txt = tempi(segs, f, x, f'{lav}/asr_MAPPA_{nome}')
        info = dict(durata=round(len(x) / SR, 2), coda_50ms=round(coda, 4), somiglianza=round(ratio, 3), metodo=m, trascritto=txt)
        if coda >= .03: print('ATTENZIONE coda', nome, coda)
        if ratio < .9: print('ATTENZIONE testo diverso', nome, ratio)
    l, _ = lufs(x); g = min(10 ** ((-16 - l) / 20), .8 / np.abs(x).max()); x = x * g
    n = int(.03 * SR); x[:n] *= np.linspace(0, 1, n); x[-n:] *= np.linspace(1, 0, n)
    info['LUFS_origine'] = l; info['tempi'] = T
    return segs, T, x, info

# ---------- immagini ----------
def disegna(lav):
    if not os.path.exists(f'{lav}/mappe/.ok'):
        run(['bash', f'{Q}/disegna.sh', f'{lav}/mappe']); run([sys.executable, f'{Q}/schede.py', f'{lav}/mappe']); open(f'{lav}/mappe/.ok', 'w')
png = lambda p: np.asarray(Image.open(p).convert('RGB'))
def fotogramma(v, i): # fotogramma i (indice esatto)
    r = run(['ffmpeg', '-v', 'error', '-ss', f'{max(0, i / FPS - .001):.4f}', '-i', v, '-frames:v', '1', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
    return np.frombuffer(r, 'u1').reshape(H, W, 3)
def mix(a, b, k): return a if k <= 0 else b if k >= 1 else (a * (1 - k) + b * k + .5).astype('u1')

def scena(nome, voce, prima, lav):
    """-> (lista di stati [(fotogramma_inizio, n_dissolvenza, immagine)], audio, cue, n_fotogrammi, ultima immagine)"""
    segs, T, x, _ = voce; V0 = 1.0; M = f'{lav}/mappe'; cue = []
    trans = pcm('-i', f'{KIT}/suoni/trans.wav') * G_TRANS
    if nome in ('SPG', 'FIN'):  # scheda con le domande, poi ogni mappa intera; 1,5 s in più dopo ogni domanda
        PAU = 1.5; pezzi = []; tt = []; t = V0; tag = [int(max(0, s - .06) * SR) for s in T] + [len(x)]; tag[0] = 0
        for i in range(len(segs)):
            y = x[tag[i]:tag[i + 1]].copy(); n = int(.01 * SR)
            if i: y[:n] *= np.linspace(0, 1, n)
            if i < len(segs) - 1: y[-n:] *= np.linspace(1, 0, n)
            pezzi.append((t, y)); tt.append(t); cue.append((t, t + len(y) / SR, segs[i]['testo'])); t += len(y) / SR + (PAU if 0 < i < len(segs) - 1 else 0.25 if i == 0 else 0)
        fine = t; stati = [(XF, XF, png(f'{M}/scheda_{nome}.png'))]
        for i in range(1, len(segs)): stati.append((int((tt[i] - .2) * FPS), XF, png(f"{M}/m{segs[i]['id']}/mappa_finale.png")))
    else:
        pezzi = [(V0, x)]; fine = V0 + len(x) / SR; stati = [(XF, XF, png(f'{M}/m{nome}/passo_00_vuota.png'))]
        f = lambda i: glob.glob(f"{M}/m{nome}/passo_{i + 1:02d}_{segs[i]['id']}.png")[0]
        for i in range(len(segs)):
            stati.append((int((V0 + T[i] - .1) * FPS), 7, png(f(i)))); cue.append((V0 + T[i], V0 + (T[i + 1] if i + 1 < len(segs) else len(x) / SR), segs[i]['testo']))
        stati.append((int((fine + .1) * FPS), 7, png(f'{M}/m{nome}/mappa_finale.png')))
    nf = int(round((fine + 3.2) * FPS)); a = np.zeros(nf * SPF, 'f4')
    def metti(t, y):
        i = int(t * SR); y = y[:len(a) - i]; a[i:i + len(y)] += y
    metti(0, trans)
    for t, y in pezzi: metti(t, y)
    metti(fine + 1.5, trans[:int(1.6 * SR)] * .8)            # soffio leggero: mai oltre 2,5 s di silenzio nei 4 s di mappa ferma
    n = int(.03 * SR); a[-n:] *= np.linspace(1, 0, n)
    return stati, a, cue, nf, stati[-1][2]
def scrivi_scena(proc, prima, stati, nf):
    base = prima; k = 0
    for i in range(nf):
        while k + 1 < len(stati) and i >= stati[k + 1][0]:
            base = stati[k][2]; k += 1
        s, n, im = stati[k]
        proc.stdin.write((prima if i < stati[0][0] else mix(base, im, (i - s + 1) / n)).tobytes())

# ---------- montaggio ----------
def chiavi(v):
    r = run(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'packet=pts_time,flags', '-of', 'csv=p=0', v], capture_output=True, text=True).stdout.split()
    return [round(float(l.split(',')[0]) * FPS) for l in r if 'K' in l], len(r)
def codificatore(out): return subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', '30', '-i', '-', *X264, out], stdin=subprocess.PIPE)
def passa(v, a, b, proc):  # fotogrammi [a,b) dall'originale nel codificatore
    if b <= a: return
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', f'{max(0, a / FPS - .001):.4f}', '-i', v, '-frames:v', str(b - a), '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
    n = 0
    while True:
        d = p.stdout.read(W * H * 3)
        if len(d) < W * H * 3: break
        proc.stdin.write(d); n += 1
    assert n == b - a, (n, a, b)
def sps(f): 
    b = run(['ffmpeg', '-v', 'error', '-i', f, '-c', 'copy', '-an', '-bsf:v', 'h264_mp4toannexb', '-frames:v', '1', '-f', 'h264', '-'], capture_output=True).stdout
    return [n for n in re.split(b'\x00\x00\x00?\x01', b) if n and n[0] & 31 in (7, 8)]
def tempo(t): return '%02d:%02d:%06.3f' % (t // 3600, t % 3600 // 60, t % 60)
def spezza(a, b, testo):  # cue di max 2 righe x 42
    import textwrap
    r = textwrap.wrap(testo, 42, break_on_hyphens=False); g = ['\n'.join(r[i:i + 2]) for i in range(0, len(r), 2)]; tot = sum(map(len, g)); t = a; o = []
    for x in g:
        d = (b - a) * len(x) / tot; o.append((t, t + d - .04, x)); t += d
    return o
def parte(np_, vox, lav, prova):
    P = PARTI[np_]; v = f'{lav}/P{np_}.mp4'; out = f'{lav}/{"PROVA" if prova else "finale"}'; tmp = f'{out}/tmp{np_}'; shutil.rmtree(tmp, ignore_errors=True); os.makedirs(tmp)
    if not os.path.exists(v):
        with open(v, 'wb') as o:
            for f in sorted(glob.glob(f"{CONS}/{P['orig']}.parte_*")): o.write(open(f, 'rb').read())
    assert hashlib.sha256(open(v, 'rb').read()).hexdigest() == open(f"{CONS}/{P['orig']}.sha256").read().split()[0], 'sha256'
    TL = json.load(open(f"{CONS}/{P['tl']}")); st = {n: t for n, t, l in TL}
    K, NF = chiavi(v); A = pcm('-i', v); print('fotogrammi', NF, 'campioni/fotogramma', len(A) / NF)
    A = np.pad(A, (0, max(0, NF * SPF - len(A))))[:NF * SPF]
    pezzi = []; aud = []; cur = 0; ins = []; cues = []; tagli = []
    def copia(a, b):  # a e b chiavi (o fine)
        if b <= a: return
        f = f'{tmp}/s{len(pezzi):02d}.mp4'
        run(['ffmpeg', '-v', 'error', '-y', *(['-ss', f'{math.ceil(a / FPS * 1e6) / 1e6:.6f}'] if a else []), '-i', v, '-map', '0:v', '-c', 'copy', '-frames:v', str(b - a), '-video_track_timescale', '15360', f]); pezzi.append((f, b - a))
    tot = 0
    for dopo, scene in P['ins']:
        c = round(st[dopo] * FPS); s = c - XF; k1 = max(k for k in K if k <= s); k2 = min([k for k in K if k >= c + XF] + [NF])
        q = A[(s - 1) * SPF:(s + 1) * SPF]; assert np.abs(q).max() < .003, ('taglio non nel silenzio', dopo, float(np.abs(q).max()))
        copia(cur, k1); aud.append(A[cur * SPF:s * SPF])
        f = f'{tmp}/s{len(pezzi):02d}.mp4'; pr = codificatore(f); passa(v, k1, s, pr); prima = fotogramma(v, s - 1); n = s - k1; L = 0
        for nome, m in scene:
            stati, a, cu, nf, ult = scena(m, VOCI[m], prima, lav); scrivi_scena(pr, prima, stati, nf)
            ini = (s + tot + L); cues += [(ini / FPS + x, ini / FPS + y, t) for x, y, t in cu]; ins.append([nome, round((ini + XF) / FPS, 3), round((nf + XF) / FPS, 3)])
            aud.append(a); prima = ult; L += nf; n += nf
        P1 = fotogramma(v, c + XF)
        for i in range(XF): pr.stdin.write(prima.tobytes())
        for i in range(XF): pr.stdin.write(mix(prima, P1, (i + 1) / (XF + 1)).tobytes())
        passa(v, c + XF, k2, pr); n += 2 * XF + k2 - c - XF; pr.stdin.close(); assert pr.wait() == 0
        pezzi.append((f, n)); tagli.append((s, L)); tot += L
        aud.append(A[s * SPF:k2 * SPF]); cur = k2
        print(dopo, 'taglio', round(s / FPS, 3), 'inserite', round(L / FPS, 2), 's', flush=True)
    copia(cur, NF); aud.append(A[cur * SPF:]); NT = NF + tot
    rif = sps(v)
    for f, n in pezzi:
        m = int(run(['ffprobe', '-v', 'error', '-select_streams', 'v', '-count_packets', '-show_entries', 'stream=nb_read_packets', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout)
        p0 = run(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'packet=pts', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout.replace(',', ' ').split()
        assert sorted(map(int, p0))[:2] == [0, 512], ('tempi del pezzo', f, sorted(map(int, p0))[:3])
        assert m == n, (f, m, n); assert sps(f) == rif, ('SPS/PPS diversi', f)
    open(f'{tmp}/l.txt', 'w').writelines(f"file '{f}'\nduration {n / FPS:.6f}\n" for f, n in pezzi)
    aa = np.concatenate(aud); assert len(aa) == NT * SPF, (len(aa), NT * SPF); aa.astype('f4').tofile(f'{tmp}/a.f32')
    fin = f"{out}/{P['nuovo']}"
    run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{tmp}/l.txt', '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-i', f'{tmp}/a.f32', '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
         '-af', 'aresample=192000,alimiter=limit=0.80:level=disabled:attack=2:release=50:latency=1,aresample=48000', '-c:a', 'aac', '-b:a', '192k', '-video_track_timescale', '15360', '-movflags', '+faststart', fin])
    # tempi di tutti i fotogrammi regolari
    r = sorted(round(float(l) * 15360) for l in run(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'packet=pts_time', '-of', 'csv=p=0', fin], capture_output=True, text=True).stdout.replace(',', ' ').split())
    d = np.diff(r); print('pacchetti', len(r), 'attesi', NT, 'passo min/max', d.min(), d.max(), 'primo', r[0]); assert len(r) == NT and d.min() >= 510 and d.max() <= 514
    # timeline
    def sposta(t, ex=0): return t + sum(L for s, L in tagli if round(t * FPS) >= s) / FPS
    N = sorted([[n, round(sposta(t), 3), l] for n, t, l in TL] + ins, key=lambda x: x[1]); json.dump(N, open(f"{out}/{P['ntl']}", 'w'), ensure_ascii=False)
    # sottotitoli: quelli della prof spostati, più la voce delle mappe
    sec = lambda x: sum(float(p) * m for p, m in zip(x.split(':'), (3600, 60, 1))); C = []
    for b in open(f"{CONS}/{P['vtt']}").read().strip().split('\n\n')[1:]:
        r = b.split('\n'); i = 0 if '-->' in r[0] else 1; a, z = r[i].split(' --> '); C.append((sposta(sec(a)), sposta(sec(a)) + sec(z.split()[0]) - sec(a), '\n'.join(r[i + 1:])))
    n0 = len(C)
    for a, b, t in cues: C += spezza(a, b, t)
    C.sort()  # sovrapposizioni (qualcuna c'era già nel file consegnato): il sottotitolo finisce quando comincia il successivo
    sov = [i for i in range(len(C) - 1) if C[i][1] > C[i + 1][0] - .001]
    for i in sov: C[i] = (C[i][0], C[i + 1][0] - .04, C[i][2])
    assert all(b > a + .1 for a, b, _ in C), 'cue troppo corto'; print('sovrapposizioni corrette', len(sov))
    open(f"{out}/{P['nvtt']}", 'w').write('WEBVTT\n\n' + '\n\n'.join(f'{tempo(a)} --> {tempo(b)}\n{t}' for a, b, t in C) + '\n')
    run([sys.executable, f'{KIT}/tools/scheda_da_timeline.py', fin, f"{out}/{P['ntl']}", f"{CONS}/{P['quiz']}", f'Nobilitazione · Parte {np_}', f"{out}/{P['nsch']}", MATERIA])
    print('cue', n0, '->', len(C), 'inserite', ins); shutil.rmtree(tmp)
    return fin
if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('--vox', default=''); ap.add_argument('--lavoro', required=True); ap.add_argument('--parte', type=int); ap.add_argument('--prova', action='store_true'); ap.add_argument('--solo_voci', action='store_true'); o = ap.parse_args()
    lav = os.path.abspath(o.lavoro); os.makedirs(lav, exist_ok=True); disegna(lav); VOCI = {}
    parti = [o.parte] if o.parte else [1, 2]
    for p in parti:
        for _, sc in PARTI[p]['ins']:
            for _, m in sc: VOCI[m] = prepara_voce(m, o.vox, lav, o.prova)
    json.dump({m: v[3] for m, v in VOCI.items()}, open(f'{lav}/controllo_voci{"_PROVA" if o.prova else ""}_{"".join(map(str, parti))}.json', 'w'), ensure_ascii=False, indent=1)
    for m, v in VOCI.items(): print('voce', m, {k: v[3].get(k) for k in ('durata', 'coda_50ms', 'somiglianza', 'LUFS_origine')})
    if not o.solo_voci:
        for p in parti: print('FATTO', parte(p, o.vox, lav, o.prova))
