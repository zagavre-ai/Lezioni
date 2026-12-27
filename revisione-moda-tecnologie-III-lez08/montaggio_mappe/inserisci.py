#!/usr/bin/env python3
"""Inserisce le mappe della prof nel video consegnato (lez08 Tecnologie). Un comando solo, quando ci sono le voci:

  python3 inserisci.py --video ORIG.mp4 --vox scambio/<tag>/vox --out CARTELLA [--asr DIR_MODELLI]

 1) voci: controllo dei bordi, volume -16 LUFS, trascrizione (kit/tools/trascrivi.py) e confronto col testo; tempi dei riquadri
 2) scene delle mappe 1920x1080 30 fps (un riquadro alla volta, giallo mentre la voce lo legge, mappa intera ferma 4 s)
 3) taglio del video consegnato sul fotogramma chiave d'inizio della pillola R<k> (e di VER per la mappa finale):
    il video originale e' COPIATO senza ricodifica, si codificano solo le scene nuove; l'audio si unisce in PCM e si codifica una volta
 4) timeline, sottotitoli, scheda, scatto dei quiz, controllo rapido
"""
import argparse, difflib, glob, json, os, re, subprocess, sys, unicodedata
import numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright
QUI = os.path.dirname(os.path.abspath(__file__)); REV = os.path.dirname(QUI); KIT = os.path.join(os.path.dirname(REV), 'kit')
ap = argparse.ArgumentParser()
for k in ('video', 'vox', 'out'): ap.add_argument('--' + k, required=True)
ap.add_argument('--asr', default=os.environ.get('TELESIO_ASR', '/tmp/asr')); ap.add_argument('--senza_controllo', action='store_true')
o = ap.parse_args(); OUT = os.path.abspath(o.out); os.makedirs(OUT, exist_ok=True)
MATERIA = 'Tecnologie dei materiali e dei processi produttivi e organizzativi della moda'; TITOLO = 'Tessuti'
NOME = 'Tecnologie_Lez8_Parte1_1080p'; VFIN = f'{OUT}/{NOME}_v3.mp4'
# (nome del pezzo nella timeline, voce, pezzo davanti al quale va inserito)
PIANO = [('MAP3', 'MAPPA_1', 'R3'), ('MAP4', 'MAPPA_2', 'R4'), ('MAP5', 'MAPPA_3', 'R5'),
         ('MAP7.1', 'MAPPA_4', 'R7'), ('MAP7.2', 'MAPPA_5', 'R7'), ('MAPF', 'MAPPA_FIN', 'VER')]
os.environ['OMP_THREAD_LIMIT'] = '1'  # tesseract: con piu' thread su macchina carica una lettura dura minuti
FPS, SR, LEAD, FERMA, FADE, DISS = 30, 48000, 1.2, 4.0, 0.4, 0.2
CHROME = '/opt/pw-browsers/chromium'
def sh(c, **k):
    r = subprocess.run(c, capture_output=True, text=True, **k)
    if r.returncode: raise RuntimeError(' '.join(map(str, c))[:300] + '\n' + r.stderr[-1500:])
    return r
def pcm(f, ch=2):
    a = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-vn', '-ac', str(ch), '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(a, np.float32).reshape(-1, ch)
nz = lambda s: re.sub(r'[^a-z0-9]', '', ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if unicodedata.category(c) != 'Mn'))

# ---------- 1) voci ----------
RAP = {}
def voce(n):
    src = f'{o.vox}/{n}.wav'; seg = json.load(open(f'{QUI}/segmenti_{n}.json')); raw = pcm(src, 1)[:, 0]
    bordo = float(np.abs(raw[-int(.05 * SR):]).max()); r = RAP[n] = {'durata_s': round(len(raw) / SR, 2), 'bordo_finale': round(bordo, 4), 'bordo_ok': bordo < .03}
    v16 = f'{OUT}/v16_{n}.wav'
    if not os.path.exists(v16):  # -19 in mono = -16 LUFS sui due canali; guadagno lineare + limitatore: il timbro della voce non cambia
        e = sh(['ffmpeg', '-v', 'info', '-i', src, '-af', 'ebur128', '-f', 'null', '-']).stderr; I = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', e)[-1])
        sh(['ffmpeg', '-v', 'error', '-y', '-i', src, '-af', f'volume={-19 - I:.2f}dB,aresample=192000,alimiter=limit=0.7:level=0,aresample=48000', '-ac', '1', v16])
    x = pcm(v16, 1)[:, 0].copy(); x = x[:int(np.nonzero(np.abs(x) > .01)[0][-1]) + int(.12 * SR)].copy()  # via solo il silenzio in coda
    k = int(.03 * SR); x[:k] *= np.linspace(0, 1, k); x[-k:] *= np.linspace(1, 0, k)
    # parole attese con l'indice del segmento
    att = [(nz(w), i) for i, s in enumerate(seg) for w in re.findall(r"[^\s]+", s['testo']) if nz(w)]
    ac = f'{OUT}/asr_{n}'
    if not os.path.exists(ac + '.json'):
        sh([sys.executable, f'{KIT}/tools/trascrivi.py', src, ac], env={**os.environ, 'TELESIO_ASR': o.asr})
    ws = []
    for s in json.load(open(ac + '.json')):
        cur = None
        for t, tok in s['parole']:
            if tok.startswith(' ') or cur is None: cur = [t, tok.strip()]; ws.append(cur)
            else: cur[1] += tok
    ws = [(t, nz(w)) for t, w in ws if nz(w)]
    sm = difflib.SequenceMatcher(None, [a for a, _ in att], [w for _, w in ws], autojunk=False)
    r['parole_attese'] = len(att); r['differenze'] = [(' '.join(a for a, _ in att[i1:i2]), ' '.join(w for _, w in ws[j1:j2])) for op, i1, i2, j1, j2 in sm.get_opcodes() if op != 'equal']
    # ancore parola->tempo, il resto interpolato sui caratteri
    cum = np.cumsum([0] + [len(a) + 1 for a, _ in att]); D = len(x) / SR
    an = [(0, 0.0)] + [(int(cum[i + q]), ws[j + q][0]) for i, j, l in sm.get_matching_blocks() for q in range(l)] + [(int(cum[-1]), D)]
    xs = [a for a, _ in an]; ys = list(np.maximum.accumulate([b for _, b in an]))
    # fine delle pause (attacco della voce)
    e = np.sqrt(np.convolve(x ** 2, np.ones(960) / 960, 'same')[::480]); muto = e < 0.012; att_v = []; c = 0
    for i, m in enumerate(muto):
        if m: c += 1
        else:
            if c >= 12: att_v.append(i / 100)
            c = 0
    tempi = []
    for i, s in enumerate(seg):
        k0 = next(k for k, (_, q) in enumerate(att) if q == i); t = float(np.interp(cum[k0], xs, ys))
        if i == 0: t = 0.0
        else:
            v = [a for a in att_v if abs(a - t) < .7 and a > (tempi[-1] if tempi else 0) + .2]
            t = min(v, key=lambda a: abs(a - t)) if v else t
        tempi.append(round(t, 2))
    r['tempi'] = dict(zip([s['id'] for s in seg], tempi)); r['tempi_su_pausa'] = sum(any(abs(a - t) < .02 for a in att_v) for t in tempi[1:]); r['segmenti'] = len(seg)
    assert all(b > a for a, b in zip(tempi, tempi[1:])), (n, tempi)
    return x, seg, tempi

# ---------- 2) scene ----------
BLU = '''<!doctype html><meta charset=utf-8><style>@font-face{font-family:Bri;src:url(file://%s/BricolageGrotesque-ExtraBold.ttf)}@font-face{font-family:FigB;src:url(file://%s/Figtree-Bold.ttf)}
html,body{margin:0;width:1920px;height:1080px;overflow:hidden;color:#fff}#b{position:absolute;inset:0}.t1{position:absolute;left:120px;right:120px;top:380px}.lab{font:700 34px FigB;letter-spacing:.18em;color:#FFE600}.big{font:800 118px/1.08 Bri;margin-top:18px}.line{display:block;margin-top:28px;width:260px;height:10px;background:#FFE600;border-radius:5px}</style>
<div id=b></div><div class=t1><div class=lab>MAPPA FINALE</div><div class=big>Tessuti</div><span class=line></span></div><script>
function render(t){const a=t/10*2*Math.PI;const x=(k,p)=>50+30*Math.sin(a*k+p),y=(k,p)=>50+30*Math.cos(a*k+p);
document.getElementById('b').style.background=`radial-gradient(circle at ${x(1,0)}%% ${y(1,1)}%%,#1C3A78 0,transparent 45%%),radial-gradient(circle at ${x(1,2.1)}%% ${y(1,3)}%%,#12306A 0,transparent 50%%),radial-gradient(circle at ${x(2,4)}%% ${y(1,5)}%%,#1A2F66 0,transparent 40%%),#0B1530`}
</script>''' % ((os.path.join(KIT, 'tools', 'mappa_font'),) * 2)
rgb = lambda p: np.asarray(Image.open(p).convert('RGB'), np.uint8)
def mappa_png(k):
    d = f'{OUT}/png/m{k}'
    if not os.path.exists(d + '/passo_99_intera.png'):
        r = sh([sys.executable, f'{QUI}/render_mappa.py', f'{QUI}/mappa_{k}.json', d, '--passi']); assert 'nessuno' in r.stdout, r.stdout
    return d
def scena(pezzo, n):
    """ritorna (mp4 senza audio, audio stereo, segmenti con i tempi nella scena)"""
    x, seg, tempi = voce(n); D = len(x) / SR; nf = round((LEAD + D + FERMA + FADE) * FPS); mp4 = f'{OUT}/sc_{pezzo}.mp4'
    fin = n == 'MAPPA_FIN'
    if fin: stati = [(LEAD + t - .15, rgb(mappa_png(s['id'][1:]) + '/passo_99_intera.png')) for s, t in list(zip(seg, tempi))[1:]]
    else:
        d = mappa_png(n[-1]); f = sorted(glob.glob(d + '/passo_*.png'))
        assert len(f) == len(seg) + 2 and all(s['id'] in os.path.basename(p) for s, p in zip(seg, f[1:-1]))
        stati = [(0, rgb(f[0]))] + [(LEAD + t - .15, rgb(p)) for t, p in zip(tempi, f[1:-1])] + [(LEAD + D, rgb(f[-1]))]
    if not os.path.exists(mp4 + '.ok'):
        ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1920x1080', '-r', '30', '-i', '-', '-an',
             '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-threads', '2', '-pix_fmt', 'yuv420p', '-r', '30', '-video_track_timescale', '15360', mp4], stdin=subprocess.PIPE)
        mix = lambda a, b, q: (a.astype(np.float32) * (1 - q) + b.astype(np.float32) * q + .5).astype(np.uint8)
        bianco = np.full((1080, 1920, 3), 255, np.uint8); notte = np.empty_like(bianco); notte[:] = (0x0B, 0x15, 0x30); cache = (None, None)
        with sync_playwright() as p:
            if fin:
                b = p.chromium.launch(executable_path=CHROME); pg = b.new_page(viewport={'width': 1920, 'height': 1080}); h = f'{OUT}/_blu.html'; open(h, 'w').write(BLU); pg.goto('file://' + h); pg.evaluate('document.fonts.ready')
                pg.wait_for_timeout(200); shot = f'{OUT}/_blu.jpg'
            for i in range(nf):
                t = i / FPS; k = max([j for j, (a, _) in enumerate(stati) if a <= t], default=-1)
                if k < 0 or (fin and k == 0 and t - stati[0][0] < DISS):
                    pg.evaluate(f'render({t})'); pg.screenshot(path=shot, type='jpeg', quality=95); blu = rgb(shot)
                if k < 0: fr = blu
                else:
                    a, im = stati[k]; q = (t - a) / DISS; pr = stati[k - 1][1] if k else (blu if fin else im); fr = im if q >= 1 or pr is im else mix(pr, im, q)
                if t < FADE: fr = mix(notte if fin else bianco, fr, t / FADE)
                if i >= nf - FADE * FPS: fr = mix(fr, bianco, (i - (nf - FADE * FPS) + 1) / (FADE * FPS))
                ff.stdin.write(fr.tobytes())
            if fin: b.close()
        ff.stdin.close(); assert ff.wait() == 0; open(mp4 + '.ok', 'w').close()
    a = np.zeros((round(nf / FPS * SR), 2), np.float32); g = lambda db: 10 ** (db / 20)
    def metti(w, t, db):
        i = int(t * SR); m = min(len(w), len(a) - i); a[i:i + m] += (w[:m] if w.ndim == 2 else w[:m, None]) * g(db)
    tr = pcm(f'{KIT}/suoni/trans.wav'); metti(tr, 0, -3); metti(x, LEAD, 0); metti(tr, LEAD + D + 1.6, -6)  # suono leggero a meta' dei 4 s fermi, contati dall'ultima parola: mai 2,5 s muti
    fo = int(.04 * SR); a[-fo:] *= np.linspace(1, 0, fo)[:, None]
    return mp4, a, [(s['testo'], LEAD + t, LEAD + (tempi[i + 1] if i + 1 < len(tempi) else D)) for i, (s, t) in enumerate(zip(seg, tempi))]

# ---------- 3) montaggio ----------
def pts(f): return [(float(l.split(',')[0]), 'K' in l) for l in sh(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'packet=pts_time,flags', '-of', 'csv=p=0', f]).stdout.split('\n') if l]
TL = json.load(open(f'{REV}/timeline_Parte1.json')); assert not any(n.startswith('MAP') for n, _, _ in TL), 'le mappe ci sono gia'
INI = {n: t for n, t, _ in TL}; tagli = sorted({INI[p] for _, _, p in PIANO})
SC = {pz: scena(pz, v) for pz, v, _ in PIANO}; json.dump(RAP, open(f'{OUT}/rapporto_voci.json', 'w'), ensure_ascii=False, indent=1)
P = pts(o.video); V0 = min(t for t, _ in P); chiavi = [t for t, k in P if k]; cut = []
for t in tagli:
    k = min(chiavi, key=lambda a: abs(a - t - V0)); assert abs(k - t - V0) < .04, ('nessun fotogramma chiave al taglio', t, k); cut.append(k)
if not glob.glob(f'{OUT}/or_*.mp4'):
    sh(['ffmpeg', '-v', 'error', '-y', '-i', o.video, '-map', '0:v', '-c', 'copy', '-f', 'segment', '-segment_times', ','.join(f'{c - V0 - .01:.4f}' for c in cut), '-reset_timestamps', '1', '-segment_format_options', 'video_track_timescale=15360', f'{OUT}/or_%02d.mp4'])
orv = sorted(glob.glob(f'{OUT}/or_*.mp4')); assert len(orv) == len(cut) + 1
bordi = [V0] + cut + [max(t for t, _ in P) + 1 / FPS]
for f, a, b in zip(orv, bordi, bordi[1:]):
    n = len(pts(f)); m = sum(a - .001 <= t < b - .001 for t, _ in P); assert n == m, (f, n, m)
def audio_per_tempi(f):
    """Il video consegnato e' una concatenazione: i pacchetti audio si sovrappongono a ogni giunta (oltre 1 s in tutto).
    Ogni pacchetto va quindi messo al suo tempo, non in fila, altrimenti la voce scivola rispetto alle labbra."""
    x = pcm(f); L = [tuple(map(int, l.strip(',').split(',')[:2])) for l in sh(['ffprobe', '-v', 'error', '-select_streams', 'a', '-show_entries', 'frame=pts,nb_samples', '-of', 'csv=p=0', f]).stdout.split() if l]
    assert sum(n for _, n in L) == len(x), (sum(n for _, n in L), len(x))
    y = np.zeros((max(p + n for p, n in L), 2), np.float32); i = c = 0
    while i < len(L):
        j = i
        while j + 1 < len(L) and L[j + 1][0] == L[j][0] + L[j][1]: j += 1
        n = L[j][0] + L[j][1] - L[i][0]; y[L[i][0]:L[i][0] + n] = x[c:c + n]; c += n; i = j + 1
    return y
aud = audio_per_tempi(o.video); parti = []  # (file video, audio, durata in secondi, nome)
for i, f in enumerate(orv):
    parti.append((f, aud[round(bordi[i] * SR) if i else 0:round(bordi[i + 1] * SR)], bordi[i + 1] - bordi[i], None))
    if i < len(cut): parti += [(SC[pz][0], SC[pz][1], len(SC[pz][1]) / SR, pz) for pz, _, d in PIANO if INI[d] == tagli[i]]
open(f'{OUT}/lista.txt', 'w').write(''.join(f"file '{f}'\nduration {d:.6f}\n" for f, _, d, _ in parti))
sh(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{OUT}/lista.txt', '-c', 'copy', '-video_track_timescale', '15360', f'{OUT}/muto.mp4'])
Q = pts(f'{OUT}/muto.mp4'); q0 = min(t for t, _ in Q); ord_ = sorted(t for t, _ in Q); starts = []; c = 0
for f, _, _, _ in parti: starts.append(ord_[c] - q0); c += len(pts(f))
assert c == len(ord_), (c, len(ord_))
# V0: il video parte 0,021 s dopo l'audio, come nel file consegnato
tot = round((V0 + ord_[-1] - q0 + 1 / FPS) * SR); mixa = np.zeros((tot, 2), np.float32)
for i, (f, a, d, nm) in enumerate(parti):
    s = round((starts[i] + V0) * SR) if i else 0; e = round((starts[i + 1] + V0) * SR) if i + 1 < len(parti) else tot; m = min(len(a), e - s); z = a[:m].copy()
    k = int(.01 * SR)
    if i: z[:k] *= np.linspace(0, 1, k)[:, None]
    if i + 1 < len(parti): z[-k:] *= np.linspace(1, 0, k)[:, None]
    mixa[s:s + m] = z; assert abs((e - s) - len(a)) < SR * .07, ('scarto audio/video', i, (e - s - len(a)) / SR)
mixa.tofile(f'{OUT}/audio.f32')
sh(['ffmpeg', '-v', 'error', '-y', '-itsoffset', f'{V0:.6f}', '-i', f'{OUT}/muto.mp4', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', f'{OUT}/audio.f32', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', VFIN]); os.remove(f'{OUT}/audio.f32')

# ---------- 4) timeline, sottotitoli, scheda, controlli ----------
orig_i = [i for i, p in enumerate(parti) if p[3] is None]
def nuovo(t):  # tempo della vecchia timeline -> tempo nuovo
    j = sum(t >= c - .001 for c in tagli); return starts[orig_i[j]] + t - ([0] + tagli)[j]
TN = []
for n, t, l in TL:
    for i, p in enumerate(parti):
        if p[3] and dict((a, d) for a, _, d in PIANO)[p[3]] == n: TN.append([p[3], round(starts[i], 3), round(p[2], 3)])
    TN.append([n, round(nuovo(t), 3), l])
json.dump(TN, open(f'{OUT}/timeline_Parte1.json', 'w'))
sec = lambda s: sum(float(x) * 60 ** k for k, x in enumerate(reversed(s.split(':')))); tc = lambda t: f'{int(t // 3600):02d}:{int(t % 3600 // 60):02d}:{t % 60:06.3f}'
cues = []
for b in open(f'{REV}/{NOME}.vtt').read().split('\n\n'):
    m = re.search(r'([\d:.]+) --> ([\d:.]+)\n(.*)', b, re.S)
    if m: a, z = sec(m[1]), sec(m[2]); s = nuovo(a); cues.append((s, s + z - a, m[3].strip()))
vecchi = len(cues)
def blocchi(txt, a, b):
    L = []; cur = ''
    for w in txt.split():
        if cur and len(cur) + len(w) + 1 > 40: L.append(cur); cur = w
        else: cur = (cur + ' ' + w).strip()
    L.append(cur); B = [L[i:i + 2] for i in range(0, len(L), 2)]; n = sum(len(' '.join(x)) for x in B); t = a
    for x in B: d = (b - a) * len(' '.join(x)) / n; cues.append((t, t + d - .05, '\n'.join(x))); t += d
for i, p in enumerate(parti):
    if p[3]:
        for t, a, b in SC[p[3]][2]: blocchi(t, starts[i] + a, starts[i] + b)
cues.sort(); assert all(a[1] <= b[0] + .45 for a, b in zip(cues, cues[1:]))
open(f'{OUT}/{NOME}.vtt', 'w').write('WEBVTT\n\n' + ''.join(f'{tc(a)} --> {tc(b)}\n{t}\n\n' for a, b, t in cues))
sh([sys.executable, f'{KIT}/tools/scheda_da_timeline.py', VFIN, f'{OUT}/timeline_Parte1.json', f'{REV}/quiz_argomenti.json', TITOLO, f'{OUT}/scheda_pubblicazione_Parte1.json', MATERIA])
durv = float(sh(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', VFIN]).stdout)
print('durata', round(durv, 2), 'fotogrammi', len(ord_), 'attesi', round(durv * 30), 'blocchi vtt', vecchi, '->', len(cues))
print('scarto massimo fra fotogrammi', round(max(b - a for a, b in zip(ord_, ord_[1:])), 4))
e = sh(['ffmpeg', '-v', 'error', '-threads', '2', '-i', VFIN, '-f', 'null', '-']).stderr; print('errori di decodifica:', e.strip()[:400] or 'nessuno')
print(subprocess.run([sys.executable, f'{REV}/montaggio/cj.py', VFIN, f'{OUT}/timeline_Parte1.json'], capture_output=True, text=True).stdout)
for n, r in RAP.items(): print(n, {k: r[k] for k in ('durata_s', 'bordo_ok', 'tempi_su_pausa', 'segmenti', 'differenze')})
if not o.senza_controllo: print(subprocess.run([sys.executable, f'{KIT}/tools/controllo_rapido.py', VFIN, TITOLO, OUT], capture_output=True, text=True).stdout[-2500:])
