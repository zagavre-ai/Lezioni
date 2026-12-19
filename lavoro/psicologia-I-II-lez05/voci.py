# -*- coding: utf-8 -*-
# Voci Kore: se esiste vox/NOME.wav la usa (normalizzata a -16 LUFS, bordi dolci, trascritta per i tempi delle frasi);
# altrimenti crea un SEGNAPOSTO muto con durata stimata. Le frasi di ogni voce sono in dati.V.
import os, json, re, subprocess, sys
import dati
LAV = '/home/user/w/lav'; VOX = os.environ.get('VOX_DIR', '/home/user/w/vox')
os.makedirs(LAV + '/voci', exist_ok=True)
def sh(c): return subprocess.run(c, capture_output=True, text=True)
def durata(p): return float(sh(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p]).stdout)
def norm(s): return re.sub(r'[^a-zàèéìòù0-9]', '', s.lower())

def parole_trascrizione(w):
    j = f'{LAV}/voci/{os.path.basename(w)[:-4]}.json'
    if not os.path.exists(j):
        subprocess.run([sys.executable, '/home/user/Lezioni/kit/tools/trascrivi.py', w, j[:-5]], capture_output=True)
    segs = json.load(open(j)); out = []
    for s in segs:
        for t, tok in s['parole']:
            if tok.startswith(' ') or not out or tok in '.,;:?!' and False: out.append([t, tok.strip(), 0])
            else: out[-1][1] += tok
    return [(t, p) for t, p, _ in out if norm(p)], segs

_cache = {}
def info(nome):
    if nome in _cache: return _cache[nome]
    frasi = dati.V[nome]; reale = os.path.exists(f'{VOX}/{nome}.wav')
    out = f'{LAV}/voci/{nome}.wav'
    if reale:
        # taglia il silenzio ai bordi, porta a -16 LUFS, dissolvenze di 30 ms, 48 kHz mono
        raw = f'{LAV}/voci/{nome}_raw.wav'
        sh(['ffmpeg', '-y', '-v', 'error', '-i', f'{VOX}/{nome}.wav', '-af',
            'silenceremove=start_periods=1:start_threshold=-50dB:start_silence=0.05,areverse,silenceremove=start_periods=1:start_threshold=-50dB:start_silence=0.05,areverse,loudnorm=I=-16:TP=-1.5:LRA=7',
            '-ar', '48000', '-ac', '1', raw])
        d = durata(raw)
        sh(['ffmpeg', '-y', '-v', 'error', '-i', raw, '-af', f'afade=t=in:d=0.03,afade=t=out:st={d - 0.04:.3f}:d=0.035', '-ar', '48000', '-ac', '1', out])
        d = durata(out)
        par, segs = parole_trascrizione(out)
        tot = sum(len(norm(f)) for f in frasi); nt = sum(len(norm(p)) for _, p in par)
        starts = []; cum = 0; cp = [0]
        for _, p in par: cp.append(cp[-1] + len(norm(p)))
        for f in frasi:
            target = cum / tot * nt; k = 0
            while k < len(par) - 1 and cp[k + 1] <= target + 0.5: k += 1
            starts.append(round(par[k][0] if par else 0, 2)); cum += len(norm(f))
        starts[0] = 0.0
        tp = f'{VOX}/{nome}_tempi.json'
        if os.path.exists(tp):
            T = json.load(open(tp)); st = []
            for k, e in enumerate(T): st += [max(0.0, e['inizio_s'] - 0.1), e['inizio_s'] - 0.1 + 1.4]
            sv = [t for t, p in par if norm(p) == 'svolgi']
            st.append(sv[-1] - 0.1 if sv else d - 6.0)
            if len(st) == len(frasi): starts = st
        r = dict(path=out, dur=d, starts=starts, reale=True, trascrizione=' '.join(p for _, p in par))
    else:
        t = 0.1; starts = []
        for f in frasi:
            starts.append(round(t, 2)); t += len(f.split()) / 2.55 + 0.30
        d = round(t + 0.2, 2)
        if not os.path.exists(out) or abs(durata(out) - d) > 0.05:
            sh(['ffmpeg', '-y', '-v', 'error', '-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=mono', '-t', str(d), out])
        r = dict(path=out, dur=d, starts=starts, reale=False)
    _cache[nome] = r; return r
