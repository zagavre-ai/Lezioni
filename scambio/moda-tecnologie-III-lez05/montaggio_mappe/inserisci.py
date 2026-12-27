#!/usr/bin/env python3
"""Inserisce le mappe della docente nella lezione già consegnata, senza rifare il montaggio.
Uso:  python3 inserisci.py --voci scambio/<TAG>/vox --rev revisione-<TAG> --lav CARTELLA_LAVORO [--segnaposto] [--da scene|monta|carte|controlli]
Fasi: scene (tempi + video delle mappe) -> monta (taglio sui fotogrammi chiave, copia di flusso) -> carte (timeline, vtt, scheda, PDF) -> controlli.
Con --segnaposto (senza --voci: rumore; con --voci: file di prova) le voci sono finte e l'uscita si chiama PROVA_*: serve solo a provare lo script, non si consegna.
I file finiti restano in LAV/consegna: si copiano sul ramo revisione dopo aver guardato foglio e rapporto."""
import argparse, base64, difflib, glob, hashlib, io, json, os, re, shutil, subprocess, sys, unicodedata
os.environ['OMP_THREAD_LIMIT'] = '1'      # tesseract: con più fili si blocca quando la macchina è carica
import numpy as np
from PIL import Image
QUI = os.path.dirname(os.path.abspath(__file__)); RADICE = os.path.dirname(QUI); sys.path.insert(0, QUI)
import render_mappa as RM
# ---- dati della lezione ---------------------------------------------------------------------------------------
NOME = 'Tecnologie_Lez5_Parte1_1080p'; TITOLO = 'Tessitura · Parte II'
MATERIA = 'Tecnologie dei materiali e dei processi produttivi e organizzativi della moda'
PRIMA_DI = {1: 'R3', 2: 'R4', 3: 'R5', 4: 'R6', 'FIN': 'VF'}     # la scena entra subito prima di questo pezzo
PEZZO = {1: 'MAP3', 2: 'MAP4', 3: 'MAP5', 4: 'MAP6', 'FIN': 'MF'}
SR, FPS, SPF = 48000, 30, 1600
FERMA, XF, BORDO = 4.0, 0.35, 0.3      # mappa intera ferma, dissolvenza tra riquadri, dissolvenza dal/al bianco
SUB = [('sessantacinque per cento', '65%'), ('venti gradi', '20 °C'), ('ottantuno del duemilaotto', '81/2008'), ('quattromila lux', '4000 lux'), ('cento lux', '100 lux'),
       ('ottantacinque', '85'), ('ottantasette', '87'), ('ottanta', '80'), ('da uno a cinque', 'da 1 a 5'), ('meno quattro per cento', '−4%'), ('più sei per cento', '+6%')]
# ---------------------------------------------------------------------------------------------------------------
def sh(*c, **k): return subprocess.run([str(x) for x in c], check=True, capture_output=True, text=True, **k)
def carica(p, sr=SR, ch=1):
    a = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-vn', '-ac', str(ch), '-ar', str(sr), '-f', 'f32le', '-'], check=True, capture_output=True).stdout
    x = np.frombuffer(a, np.float32); return x.reshape(-1, ch).copy() if ch > 1 else x.copy()
def scrivi(p, x):
    x = x if x.ndim == 2 else np.stack([x, x], 1)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-c:a', 'pcm_s24le', p], input=x.astype(np.float32).tobytes(), check=True)
def lufs(p):
    e = subprocess.run(['ffmpeg', '-v', 'info', '-nostats', '-i', p, '-vn', '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', e)[-1]), float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS', e)[-1])
def norma(t):
    t = unicodedata.normalize('NFD', t.lower()); t = ''.join(c for c in t if not unicodedata.combining(c)); return re.findall(r'[a-z0-9]+', t.replace('double face', 'doubleface'))
def silenzi(x, sr=SR):
    """[(inizio, fine)] delle pause interne >= 0,08 s"""
    w = sr // 100; n = len(x) // w; e = 20 * np.log10(np.sqrt((x[:n * w].reshape(n, w) ** 2).mean(1)) + 1e-7)
    s = e < max(-46, np.percentile(e, 90) - 32); out = []; i = 0
    while i < n:
        if s[i]:
            j = i
            while j < n and s[j]: j += 1
            if j - i >= 8 and i > 0 and j < n: out.append((i / 100, j / 100))
            i = j
        else: i += 1
    return out
_rec = None
def trascrivi(x):
    """parole [[t, parola]] con Parakeet (stesso motore di kit/tools/trascrivi.py)"""
    global _rec
    import sherpa_onnx
    D = os.environ.get('TELESIO_ASR', '/tmp/asr'); P = f'{D}/sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8/'
    if _rec is None:
        _rec = sherpa_onnx.OfflineRecognizer.from_transducer(encoder=P + 'encoder.int8.onnx', decoder=P + 'decoder.int8.onnx', joiner=P + 'joiner.int8.onnx',
                                                             tokens=P + 'tokens.txt', model_type='nemo_transducer', num_threads=2)
    y = x[::3] if SR == 48000 else x; W = []           # 48k -> 16k dopo un filtro semplice
    y = np.convolve(x, np.ones(3) / 3, 'same')[::3]; t0 = 0; L = len(y); sil = [((a + b) / 2) for a, b in silenzi(x)]
    while t0 < L / 16000 - 0.05:
        fine = [s for s in sil if t0 + 6 < s <= t0 + 20]; t1 = fine[-1] if fine and L / 16000 - t0 > 20 else min(L / 16000, t0 + 24)
        st = _rec.create_stream(); st.accept_waveform(16000, y[int(t0 * 16000):int(t1 * 16000)]); _rec.decode_stream(st); r = st.result
        for t, k in zip(r.timestamps, r.tokens):
            if k[:1] in ' ▁' or not W: W.append([t0 + t, k.strip(' ▁')])
            else: W[-1][1] += k
        t0 = t1
    return W
def allinea(seg, x, trascr):
    """inizio di ogni segmento (s) nella voce; metodo e somiglianza"""
    dur = len(x) / SR; car = np.cumsum([0] + [len(s['testo']) + 6 for s in seg]); stima = list(car[:-1] / car[-1] * dur); met = 'stima sui caratteri'; som = None; testo = ''
    if trascr:
        W = trascrivi(x); testo = ' '.join(w for _, w in W); a = []; ia = []
        for k, s in enumerate(seg):
            for w in norma(s['testo']): a.append(w); ia.append(k)
        b = []; tb = []
        W = [[t, w] for t, w in W]
        for i in range(len(W) - 1):          # «Double face» scritto in due parole dal trascrittore
            if norma(W[i][1]) == ['double'] and norma(W[i + 1][1])[:1] == ['face']: W[i][1] = 'doubleface'; W[i + 1][1] = ''
        for t, w in W:
            for z in norma(w): b.append(z); tb.append(t)
        sm = difflib.SequenceMatcher(None, a, b, autojunk=False); som = round(difflib.SequenceMatcher(None, ' '.join(a), ' '.join(b), autojunk=False).ratio(), 3)
        P = {}; primi = []
        for i, j, n in sm.get_matching_blocks():
            for q in range(n): P[i + q] = tb[j + q]
        for k in range(1, len(seg)):
            i0 = ia.index(k); v = [i for i in range(i0, len(a)) if i in P and ia[i] == k][:1]
            if not v or v[0] != i0: primi.append((seg[k]['id'], a[i0]))
            if v: stima[k] = P[v[0]] - 0.28 * (v[0] - i0)
        met = 'trascrizione'; print('   prime parole non riconosciute:', primi)
    S = silenzi(x); T = [0.0]; tagli = [0.0]; agg = []
    for k in range(1, len(seg)):       # si aggancia alla pausa più vicina, preferendo le pause lunghe (fine frase)
        c = [(abs(b - stima[k]) - 0.6 * min(b - a, 0.6), a, b) for a, b in S if a > T[-1] + 0.25 and abs(b - stima[k]) < (0.9 if trascr else 2.5)]
        if c: _, a, b = min(c); print('   pausa breve prima di', seg[k]['id'], round(b - a, 2)) if b - a < .45 else None; T.append(b); tagli.append((a + b) / 2); agg.append(True)
        else: T.append(max(stima[k], T[-1] + 0.4)); tagli.append(None); agg.append(False)
    return T, tagli, dict(metodo=met, somiglianza=som, testo=testo, agganci=f'{sum(agg)}/{len(agg)}')
def voce(nome, seg, cart, finta, pausa):
    """voce pulita con una piccola pausa in più tra i segmenti; tempi (inizio, fine) dei segmenti"""
    if finta:
        rng = np.random.default_rng(5); y = []
        for s in seg:
            n = int((len(s['testo']) / 15 + .3) * SR); t = np.arange(n) / SR
            y += [np.convolve(rng.normal(0, .25, n), np.ones(12) / 12, 'same') * (0.55 + .45 * np.sin(2 * np.pi * 3 * t)), np.zeros(int(.35 * SR))]
        x = np.concatenate(y)
    else:
        f = f'{cart}/{nome}_R2.wav' if os.path.exists(f'{cart}/{nome}_R2.wav') else f'{cart}/{nome}.wav'; x = carica(f)
    v = np.where(np.abs(x) > 0.008)[0]; x = x[max(0, v[0] - int(.04 * SR)):v[-1] + int(.12 * SR)]
    T, tagli, info = allinea(seg, x, not finta); out = []; ini = []; prec = 0; pos = 0
    for k in range(len(seg)):          # ogni segmento: dal suo taglio (nel mezzo della pausa) al successivo
        nxt = tagli[k + 1] if k + 1 < len(seg) else None
        fine = len(x) if k + 1 == len(seg) else int((nxt if nxt is not None else T[k + 1]) * SR)
        p = x[prec:fine].copy(); ini.append((pos + max(0, T[k] * SR - prec)) / SR)
        if k == 0 or tagli[k] is not None: n = int(.012 * SR); p[:n] *= np.linspace(0, 1, n)
        if k + 1 == len(seg) or nxt is not None: n = int(.012 * SR); p[-n:] *= np.linspace(1, 0, n)
        out.append(p); pos += len(p)
        if nxt is not None: out.append(np.zeros(int(pausa * SR))); pos += int(pausa * SR)
        prec = fine
    y = np.concatenate(out); n = int(.03 * SR); y[:n] *= np.linspace(0, 1, n); y[-n:] *= np.linspace(1, 0, n)
    tmp = f'{A.lav}/_v.wav'; scrivi(tmp, y); L, _ = lufs(tmp); y *= 10 ** ((-16.5 - L) / 20); scrivi(tmp, y)
    sh('ffmpeg', '-v', 'error', '-y', '-i', tmp, '-af', 'aresample=192000,alimiter=limit=0.72:level=disabled:latency=1,aresample=48000', '-c:a', 'pcm_s24le', f'{A.lav}/{nome}_pulita.wav'); y = carica(f'{A.lav}/{nome}_pulita.wav', ch=2)[:, 0]   # un canale: il mix a mono di ffmpeg alza di 3 dB
   
    info['ultimi_50ms'] = round(float(np.abs(y[-int(.05 * SR):]).max()), 4); info['durata_s'] = round(len(y) / SR, 2)
    if info['ultimi_50ms'] >= 0.03: raise SystemExit(f'{nome}: bordo finale troppo alto {info}')
    return y, ini, info
def scheda_fin(specs):
    r = ''.join(f'<div class="r"><b>{s["n"]}</b>{RM.html.escape(s["titolo"])}</div>' for s in specs)
    return (f'<!doctype html><meta charset="utf-8"><style>{RM.css(34)} body{{width:1920px;height:1080px;overflow:hidden;color:#fff;font-family:Figtree;'
            'background:radial-gradient(circle at 15% 18%,rgba(32,96,175,.55),transparent 30%),radial-gradient(circle at 88% 82%,rgba(32,96,175,.65),transparent 34%),#0B1530;padding:95px 100px}'
            '.e{color:#FFE600;font-weight:700;font-size:30px;letter-spacing:4px}h1{font-family:"Bricolage Grotesque";font-weight:800;font-size:72px;margin:14px 0 50px}'
            '.r{border:2px solid rgba(255,255,255,.3);border-radius:18px;padding:26px 34px;font-size:42px;font-weight:600;margin-bottom:26px;background:rgba(255,255,255,.05)}.r b{color:#FFE600;margin-right:24px}'
            f'.f{{position:absolute;left:60px;bottom:22px;font-size:20px;font-weight:700;opacity:.75}}</style><div class="e">RIPASSO FINALE</div><h1>Le mappe della lezione</h1>{r}<div class="f">{MATERIA}</div><script>window.__ok=1</script>')
def scene():
    from playwright.sync_api import sync_playwright
    specs = [json.load(open(f'{QUI}/spec/mappa_{n}.json')) for n in (1, 2, 3, 4)]; tr = carica(f'{RADICE}/kit/suoni/trans.wav') * 0.6; R = {}
    with sync_playwright() as p:
        b, pg = RM.apri(p); intere = {}
        def foto(): return np.asarray(Image.open(io.BytesIO(pg.screenshot())).convert('RGB'))
        for K in (1, 2, 3, 4, 'FIN'):
            nome = f'MAPPA_{K}'; seg = json.load(open(f'{QUI}/segmenti_{nome}.json'))
            y, ini, info = voce(nome, seg, A.voci, A.segnaposto and not A.voci, 1.0 if K == 'FIN' else 0.2); T0 = 0.9
            if K == 'FIN':
                RM.carica(pg, scheda_fin(specs), f'{A.lav}/_t.html'); im = [foto()] + [intere[n] for n in (1, 2, 3, 4)]; t = [0.0] + [T0 + a - .25 for a in ini[1:]]
            else:
                sp = specs[K - 1]; RM.carica(pg, RM.pagina([sp]), f'{A.lav}/_t.html'); im = []
                for s in RM.stati(sp): pg.evaluate('([i,v,a,n])=>stato(i,v,a,n)', [f'mp{K}', *s]); im.append(foto())
                intere[K] = im[-1]; t = [0.0] + [T0 + a - .12 for a in ini]
            ve = T0 + len(y) / SR; hs = ve + .3
            if K != 'FIN': t.append(hs)
            fine = hs + XF + FERMA + BORDO; N = round(fine * FPS); au = np.zeros((N + 1) * SPF, np.float32)
            def metti(s, x): i = int(s * SR); au[i:i + len(x)] += x[:len(au) - i]
            metti(T0, y); metti(hs + .3, tr); metti(N / FPS - 1.35, tr); au = au[:N * SPF]; scrivi(f'{A.lav}/scena_{K}.wav', au)
            ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1920x1080', '-r', '30', '-i', '-', '-an', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19',
                                   '-pix_fmt', 'yuv420p', '-profile:v', 'high', '-level', '4.0', '-x264-params', 'open-gop=0', '-threads', '2', '-video_track_timescale', '15360', f'{A.lav}/scena_{K}.mp4'], stdin=subprocess.PIPE)
            cache = (None, None)
            for f in range(N):
                s = f / FPS; k = max(i for i, z in enumerate(t) if z <= s + 1e-6); al = min(1, (s - t[k] + 1 / FPS) / XF) if k else 1; wh = min(1, (f + 1) / (BORDO * FPS), (N - f) / (BORDO * FPS))
                key = (k, al >= 1, wh >= 1)
                if al >= 1 and wh >= 1 and cache[0] == key: buf = cache[1]
                else:
                    q = im[k] if al >= 1 else im[k - 1] * (1 - al) + im[k] * al
                    if wh < 1: q = q * wh + 255 * (1 - wh)
                    buf = np.clip(np.rint(q), 0, 255).astype(np.uint8).tobytes(); cache = (key, buf)
                ff.stdin.write(buf)
            ff.stdin.close(); assert ff.wait() == 0
            R[str(K)] = dict(fotogrammi=N, durata_s=round(N / FPS, 3), voce=info, segmenti=[dict(id=s['id'], testo=s['testo'], a=round(T0 + a, 2), b=round(T0 + (ini[i + 1] - .1 if i + 1 < len(ini) else len(y) / SR), 2)) for i, (s, a) in enumerate(zip(seg, ini))])
            print(nome, R[str(K)]['durata_s'], 's', {k: v for k, v in info.items() if k != 'testo'}, flush=True)
        b.close()
    json.dump(R, open(f'{A.lav}/scene.json', 'w'), ensure_ascii=False, indent=1)
def fotogrammi(v): return int(sh('ffprobe', '-v', 'error', '-count_packets', '-select_streams', 'v:0', '-show_entries', 'stream=nb_read_packets', '-of', 'csv=p=0', v).stdout.strip().strip(','))
def originale():
    o = f'{A.lav}/orig.mp4'; atteso = [l.split()[0] for l in open(glob.glob(f'{A.rev0}/{NOME}.mp4.sha256')[0]) if '.part' not in l][0]
    def h(): 
        d = hashlib.sha256()
        with open(o, 'rb') as f:
            for z in iter(lambda: f.read(1 << 22), b''): d.update(z)
        return d.hexdigest()
    if not os.path.exists(o) or h() != atteso:
        with open(o, 'wb') as f:
            for p in sorted(glob.glob(f'{A.rev0}/{NOME}.mp4.part[0-9][0-9]')): f.write(open(p, 'rb').read())
        assert h() == atteso, 'sha256 del video consegnato non torna'
    return o
def monta():
    o = originale(); TL = json.load(open(f'{A.rev0}/timeline_Parte1.json')); R = json.load(open(f'{A.lav}/scene.json')); st = {n: round(t * FPS) for n, t, l in TL}; tot = fotogrammi(o)
    ordine = [1, 2, 3, 4, 'FIN']; cut = [st[PRIMA_DI[k]] for k in ordine]; assert cut == sorted(cut)
    kf = {round(float(z.split(',')[0]) * FPS) for z in sh('ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'packet=pts_time,flags', '-of', 'csv=p=0', o).stdout.split() if 'K' in z}
    assert all(c in kf for c in cut), f'il taglio non cade su un fotogramma chiave: {[c for c in cut if c not in kf]}'
    for f in glob.glob(f'{A.lav}/seg_*.mp4'): os.remove(f)
    sh('ffmpeg', '-v', 'error', '-y', '-i', o, '-map', '0:v', '-c', 'copy', '-f', 'segment', '-segment_frames', ','.join(map(str, cut)), '-reset_timestamps', '1', '-segment_format_options', 'video_track_timescale=15360', f'{A.lav}/seg_%d.mp4')
    lim = [0] + cut + [tot]; attesi = [b - a for a, b in zip(lim, lim[1:])]; avuti = [fotogrammi(f'{A.lav}/seg_{i}.mp4') for i in range(6)]; assert attesi == avuti, (attesi, avuti)
    x = carica(o, ch=2); x = np.pad(x, ((0, max(0, tot * SPF - len(x))), (0, 0)))[:tot * SPF]; au = []; lista = ''
    for i in range(6):
        lista += f"file 'seg_{i}.mp4'\n"; au.append(x[lim[i] * SPF:lim[i + 1] * SPF])
        if i < 5: lista += f"file 'scena_{ordine[i]}.mp4'\n"; au.append(carica(f'{A.lav}/scena_{ordine[i]}.wav', ch=2))
    open(f'{A.lav}/lista.txt', 'w').write(lista); scrivi(f'{A.lav}/audio.wav', np.concatenate(au)); fin = sum(len(z) for z in au) // SPF
    V = f'{A.cons}/{PRE}{NOME}.mp4'
    sh('ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{A.lav}/lista.txt', '-i', f'{A.lav}/audio.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-af', 'aresample=192000,alimiter=limit=0.8:level=disabled:latency=1,aresample=48000',   # picchi veri: limite a 192 kHz
      
       '-c:a', 'aac', '-b:a', '192k', '-ar', SR, '-video_track_timescale', '15360', '-movflags', '+faststart', V)
    assert fotogrammi(V) == fin, (fotogrammi(V), fin); print('montato', V, fin, 'fotogrammi', round(fin / FPS, 3), 's')
    out = []; agg = 0
    for n, t, l in TL:
        for k in ordine:
            if PRIMA_DI[k] == n: d = R[str(k)]['fotogrammi']; out.append([PEZZO[k], round((round(t * FPS) + agg) / FPS, 3), round(d / FPS, 3)]); agg += d
        out.append([n, round((round(t * FPS) + agg) / FPS, 3), l])
    json.dump(out, open(f'{A.cons}/timeline_Parte1.json', 'w'))
def ts(t): return '%02d:%02d:%06.3f' % (t // 3600, t % 3600 // 60, t % 60)
def righe(t, n=42):
    r = ['']
    for w in t.split():
        if len(r[-1]) + len(w) + 1 > n and r[-1]: r.append(w)
        else: r[-1] = (r[-1] + ' ' + w).strip()
    return r
def carte():
    TL = json.load(open(f'{A.cons}/timeline_Parte1.json')); V0 = {n: t for n, t, l in json.load(open(f'{A.rev0}/timeline_Parte1.json'))}; st = {n: t for n, t, l in TL}; R = json.load(open(f'{A.lav}/scene.json'))
    # sottotitoli: i blocchi già consegnati (fatti sul video finale) si spostano; si aggiungono quelli delle mappe
    sec = lambda z: sum(float(a) * b for a, b in zip(z.split(':'), (3600, 60, 1))); tagli = sorted((V0[PRIMA_DI[k]], R[str(k)]['durata_s']) for k in (1, 2, 3, 4, 'FIN')); C = []
    for bl in re.split(r'\n\s*\n', open(glob.glob(f'{A.rev0}/*.vtt')[0], encoding='utf-8').read().replace('\r', '')):
        m = re.search(r'([\d:.]+) --> ([\d:.]+)[^\n]*\n(.+)', bl, re.S)
        if not m: continue
        a, b = sec(m[1]), sec(m[2]); s = sum(d for t, d in tagli if t <= a + .02)
        for t, d in tagli:
            if a < t - .02 < b: b = t - .05
        C.append([a + s, b + s, m[3].strip()])
    vecchi = len(C)
    for k in (1, 2, 3, 4, 'FIN'):
        for s in R[str(k)]['segmenti']:
            t = s['testo']
            for a, b in SUB: t = t.replace(a, b)
            r = righe(t); g = ['\n'.join(r[i:i + 2]) for i in range(0, len(r), 2)]; L = [len(z) for z in g]; p = s['a']
            for z, l in zip(g, L): d = (s['b'] - s['a']) * l / sum(L); C.append([st[PEZZO[k]] + p, st[PEZZO[k]] + p + d, z]); p += d
    C.sort(key=lambda c: c[0])
    for a, b in zip(C, C[1:]): a[1] = min(a[1], b[0])
    assert all(b > a for a, b, _ in C)
    open(f'{A.cons}/Tecnologie_Lez5_Parte1.vtt', 'w', encoding='utf-8').write('WEBVTT\n\n' + '\n\n'.join(f'{ts(a)} --> {ts(b)}\n{t}' for a, b, t in C) + '\n'); print('sottotitoli', vecchi, '+', len(C) - vecchi)
    print(sh(sys.executable, f'{RADICE}/kit/tools/scheda_da_timeline.py', f'{A.cons}/{PRE}{NOME}.mp4', f'{A.cons}/timeline_Parte1.json', f'{A.rev0}/quiz_argomenti.json', TITOLO, f'{A.cons}/scheda_pubblicazione_Parte1.json', MATERIA).stdout.strip()); pdf()
def pdf():
    """A4 orizzontale, vettoriale con testo selezionabile: copertina delle slide + «MAPPE», una pagina per mappa"""
    from playwright.sync_api import sync_playwright
    specs = [json.load(open(f'{QUI}/spec/mappa_{n}.json')) for n in (1, 2, 3, 4)]; c = base64.b64encode(open(f'{QUI}/copertina_slide.png', 'rb').read()).decode()
    ex = ('@page{size:1920px 1357px;margin:0} .pg{width:1920px;height:1357px;position:relative;overflow:hidden;page-break-after:always;background:#fff} .pg:last-of-type{page-break-after:auto} .z{position:absolute;left:0;top:118px}'
          '.pie{position:absolute;left:60px;right:60px;bottom:40px;display:flex;justify-content:space-between;font-family:Figtree;font-weight:700;font-size:26px;color:#2060AF}'
          '.mm{position:absolute;left:300px;top:346px;background:#FFE600;color:#0B1530;font-family:"Bricolage Grotesque";font-weight:800;font-size:54px;line-height:1;padding:10px 26px;border-radius:14px}'
          '.inv{position:absolute;left:64px;top:160px;font-size:30px;color:transparent;width:900px}')
    cop = (f'<div class="pg"><div class="z" style="width:1920px;height:1080px"><img src="data:image/png;base64,{c}" style="width:1920px;height:1080px;display:block"><div class="mm">MAPPE</div><div class="inv">{MATERIA}. {TITOLO}. Mappe</div></div></div>')
    h = RM.pagina(specs, ex, lambda i, z: (cop if i == 0 else '') + f'<div class="pg"><div class="z">{z}</div><div class="pie"><span>{MATERIA}</span><span>Pagina {i + 2}</span></div></div>')
    f = f'{A.cons}/Tecnologie_Lez5_Mappe.pdf'
    with sync_playwright() as p:
        b, pg = RM.apri(p); RM.carica(pg, h, f'{A.lav}/_p.html'); pg.pdf(path=f'{A.lav}/_m.pdf', prefer_css_page_size=True, print_background=True); b.close()
    from pypdf import PdfReader, PdfWriter, Transformation, PageObject
    W = PdfWriter(); aw, ah = 841.89, 595.276
    for q in PdfReader(f'{A.lav}/_m.pdf').pages:
        z = aw / float(q.mediabox.width); n = PageObject.create_blank_page(width=aw, height=ah); n.merge_transformed_page(q, Transformation().scale(z).translate(0, (ah - z * float(q.mediabox.height)) / 2)); W.add_page(n)
    W.add_metadata({'/Title': f'{MATERIA} · {TITOLO} · Mappe'}); W.compress_identical_objects(); W.write(f); print('PDF mappe', len(W.pages), 'pagine')
def controlli():
    V = f'{A.cons}/{PRE}{NOME}.mp4'; r = sh(sys.executable, f'{RADICE}/kit/tools/controllo_rapido.py', V, TITOLO, A.cons).stdout; j = json.loads(r); print({k: j[k] for k in ('durata_min', 'peso_MB', 'LUFS', 'picco_dBTP', 'pause_mute', 'ERRORI', 'ESITO')})
    # giunzioni: niente salti (il fotogramma prima e quello dopo ogni taglio sono quasi bianchi) e decodifica senza errori
    TL = json.load(open(f'{A.cons}/timeline_Parte1.json')); ma = []
    for i, (n, t, l) in enumerate(TL):
        if n in PEZZO.values():
            for tt in (t, t + l):
                e = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{tt - 1 / 60:.4f}', '-i', V, '-frames:v', '1', '-vf', 'scale=64:36,format=gray', '-f', 'rawvideo', '-'], capture_output=True); g = np.frombuffer(e.stdout, np.uint8); ma.append((n, round(tt, 2), round(float(g.mean())) if len(g) else 'ERR', e.stderr.decode()[:80]))
    print('giunzioni (luminosità media, 255 = bianco):', ma)
    q = f'{A.lav}/_jingle.py'; open(q, 'w').write(open(f'{RADICE}/kit/tools/controllo_jingle.py').read().replace('/home/claude/v5/snd/quiz.wav', f'{RADICE}/kit/suoni/quiz.wav'))
    print(subprocess.run([sys.executable, q, V, f'{A.cons}/timeline_Parte1.json'], capture_output=True, text=True).stdout)
    e = subprocess.run(['ffmpeg', '-v', 'error', '-threads', '2', '-i', V, '-map', '0:v', '-f', 'null', '-'], capture_output=True, text=True).stderr; print('errori di decodifica:', e[:300] or 'nessuno')
    if not A.segnaposto:
        for f in glob.glob(f'{A.cons}/{NOME}.mp4.part*'): os.remove(f)
        sh('split', '-b', '90M', '-d', '-a', '2', V, V + '.part'); open(V + '.sha256', 'w').write(''.join(f'{hashlib.sha256(open(p, "rb").read()).hexdigest()}  {os.path.basename(p)}\n' for p in sorted(glob.glob(V + '.part*')) + [V])); print(open(V + '.sha256').read())
if __name__ == '__main__':
    P = argparse.ArgumentParser(); P.add_argument('--voci', default=''); P.add_argument('--rev', dest='rev0', required=True); P.add_argument('--lav', required=True); P.add_argument('--segnaposto', action='store_true'); P.add_argument('--da', default='scene'); P.add_argument('--solo'); A = P.parse_args()
    PRE = 'PROVA_' if A.segnaposto else ''; A.lav = os.path.abspath(A.lav); A.cons = f'{A.lav}/{PRE}consegna'; os.makedirs(A.cons, exist_ok=True)
    F = [scene, monta, carte, controlli]; nomi = [f.__name__ for f in F]
    for f in (F[nomi.index(A.da):] if not A.solo else [dict(zip(nomi + ['pdf'], F + [pdf]))[A.solo]]): f()
