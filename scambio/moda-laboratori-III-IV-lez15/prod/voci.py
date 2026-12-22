# Voci Kore: percorso del file, durata, tempi delle parole (trascrizione) e allineamento con il testo.
import os, re, json, subprocess, difflib, sys, math
sys.path.insert(0, '/home/user/w/prod')
from engine import dur_wav, sh
VOX = '/home/user/w/vox'
PH = '/home/user/w/vox_segnaposto'
os.makedirs(PH, exist_ok=True)
norm = lambda w: re.sub(r"[^\w]", '', w.lower())

def parole(testo): return testo.split()

def reale(nome): return os.path.exists(f'{VOX}/{nome}.wav')

def path(nome, testo=None):
    if reale(nome): return f'{VOX}/{nome}.wav'
    p = f'{PH}/{nome}.wav'
    if not os.path.exists(p):
        d = max(1.5, len(parole(testo)) / 2.35)
        # segnaposto: rumore rosa molto basso (ci vuole un segnale perché non risulti pausa muta)
        sh(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', f'anoisesrc=d={d:.2f}:c=pink:a=0.02:r=48000', '-af', 'lowpass=f=1800,tremolo=f=4:d=0.6', '-ac', '2', p])
    return p

def tempi_parole(nome, testo):
    """tempo di inizio di ogni parola del testo (allineato con la trascrizione se la voce è vera)."""
    tw = parole(testo); d = dur_wav(path(nome, testo))
    cache = f'{VOX}/{nome}.words.json'
    if reale(nome):
        if not os.path.exists(cache):
            subprocess.run([sys.executable, '/home/user/Lezioni/kit/tools/trascrivi.py', f'{VOX}/{nome}.wav', f'{VOX}/{nome}.asr'], check=True, capture_output=True)
            segs = json.load(open(f'{VOX}/{nome}.asr.json'))
            W = []; cur = ''; t0 = None
            for s in segs:
                for t, tok in s['parole']:
                    if tok.startswith(' ') or t0 is None:
                        if cur: W.append((t0, cur))
                        cur = tok.strip(); t0 = t
                    else: cur += tok
            if cur: W.append((t0, cur))
            json.dump(W, open(cache, 'w'))
        aw = json.load(open(cache))
        a = [norm(w) for w in tw]; b = [norm(w[1]) for w in aw]
        sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
        T = [None] * len(tw)
        for i, j, n in sm.get_matching_blocks():
            for k in range(n): T[i + k] = aw[j + k][0]
        # interpola i buchi
        known = [i for i, t in enumerate(T) if t is not None]
        if not known: return [d * i / len(tw) for i in range(len(tw))], d
        for i in range(len(T)):
            if T[i] is None:
                l = max([k for k in known if k < i], default=None); r = min([k for k in known if k > i], default=None)
                if l is None: T[i] = max(0.0, T[r] - 0.35 * (r - i))
                elif r is None: T[i] = T[l] + 0.35 * (i - l)
                else: T[i] = T[l] + (T[r] - T[l]) * (i - l) / (r - l)
        return T, d
    # segnaposto: tempi proporzionali ai caratteri
    ch = [len(w) + 1 for w in tw]; tot = sum(ch); acc = 0; T = []
    for c in ch: T.append(d * acc / tot); acc += c
    return T, d

def parti(nome, testi_parti):
    """testi_parti: frasi consecutive che formano il testo della voce. Ritorna [(inizio, fine)], durata."""
    testo = ' '.join(testi_parti)
    T, d = tempi_parole(nome, testo)
    out = []; k = 0
    for p in testi_parti:
        n = len(parole(p)); out.append(T[k]); k += n
    res = []
    for i, a in enumerate(out):
        b = out[i + 1] if i + 1 < len(out) else d
        res.append((a, b))
    return res, d
