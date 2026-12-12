import sys, json, re, subprocess, numpy as np, difflib, os, glob
sys.path.insert(0, '/tmp/w')
from cuts import piece, durata, PEZZI, T
from eng import TESTI, B, voce, dur
import pieces_k as K
out = {}
def pcm(f, ss=None, t=None):
    c = ['ffmpeg', '-v', 'error'] + (['-ss', str(ss), '-t', str(t)] if ss is not None else []) + ['-i', f, '-vn', '-ac', '1', '-ar', '48000', '-f', 's16le', '-']
    return np.frombuffer(subprocess.run(c, capture_output=True).stdout, np.int16).astype(float) / 32768
def hf_lf(x):
    n = 2 ** int(np.log2(len(x))); X = np.abs(np.fft.rfft(x[:n] * np.hanning(n))) ** 2; f = np.fft.rfftfreq(n, 1 / 48000)
    return 10 * np.log10(X[f > 4000].sum() / X[f > 100].sum())
# timbro: finale vs originale (tratti di 120 s dentro D1, D3, D5)
rows = []
tl = {p: json.load(open(f'/tmp/w/consegna/timeline_Parte{p}.json')) for p in (1, 2)}
for p, nome, off in [(1, 'D1', 200), (1, 'D3', 200), (2, 'D5', 100), (2, 'D6', 100)]:
    t0 = [t for n, t, d in tl[p] if n == nome][0]; pc = piece(nome)
    v = f'/tmp/w/fin/Storia_arte_Lez8_Parte{p}_1080p.mp4'
    xf = pcm(v, t0 + off, 120)
    xo = pcm('/tmp/w/video.mp4', pc['start'] + off, 120)   # senza tagli nel tratto (approssimato)
    rows.append((p, nome, round(hf_lf(xo), 1), round(hf_lf(xf), 1)))
out['timbro'] = rows
# voci: bordi e somiglianza
VT = json.load(open('/tmp/w/voci_trasc.json'))
def nz(s): return re.findall(r'[a-zàèéìòù]+', s.lower())
vr = []
for f in sorted(glob.glob(B + 'v_*.wav')):
    n = os.path.basename(f)[2:-4]
    x = pcm(f)
    a = float(np.abs(x[:2400]).max()); b = float(np.abs(x[-2400:]).max())
    asr = ' '.join(p['testo'] for p in VT[n]['parti']) if n in VT else ''
    sim = difflib.SequenceMatcher(None, nz(K.cifre(TESTI[n])), nz(asr)).ratio() if n in TESTI and asr else None
    vr.append((n, round(dur(f), 1), round(a, 3), round(b, 3), None if sim is None else round(sim, 2)))
out['voci'] = vr
# tagli
tg = []
for p, names in [(1, ['D0', 'D1', 'D2', 'D3', 'D4']), (2, ['D5', 'D6'])]:
    for n in names:
        pc = piece(n); segs = pc['segs']
        last = segs[-1]['testo'].split(); first = segs[0]['testo'].split()
        tg.append((n, round(pc['start'] / 60, 2), round(pc['end'] / 60, 2), ' '.join(first[:6]), ' '.join(last[-8:]), 'sì' if segs[-1]['testo'].strip()[-1:] in '.?!' else 'NO', len(pc['iv']) - 1))
out['tagli'] = tg
json.dump(out, open('/tmp/w/consegna/misure.json', 'w'), ensure_ascii=False, indent=1)
for k, v in out.items():
    print(k)
    for r in v: print(' ', r)
