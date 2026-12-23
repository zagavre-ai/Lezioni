# Voci Kore: normalizzazione, segnaposto, allineamento delle frasi sui tempi reali
import os, re, json, subprocess, difflib, sys
sys.path.insert(0, '/tmp/w/prod')
import spec_voci
W = '/tmp/w'
RAW, NORM, PH = f'{W}/vox', f'{W}/vox_n', f'{W}/vox_ph'
for d in (RAW, NORM, PH, f'{W}/vox_al'): os.makedirs(d, exist_ok=True)
TXT = {k: v for k, v in spec_voci.V.items()}
COMP = {x['nome']: x['testo'] for x in json.load(open('/tmp/w/prod/testi_voci.json'))}
TXT.update(COMP)

def est(txt): return max(1.2, len(txt.split()) / 2.55 + 0.3)

def norm(name):
    src = f'{RAW}/{name}.wav'; dst = f'{NORM}/{name}.wav'
    if os.path.exists(dst): return dst
    r = subprocess.run(['ffmpeg', '-hide_banner', '-i', src, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
    I = float(r.split('Integrated loudness:')[1].split('I:')[1].split('LUFS')[0])
    g = -16 - I
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-af', f'volume={g:.2f}dB,alimiter=limit=0.85:level=disabled,aresample=48000,aformat=channel_layouts=mono,afade=t=in:d=0.03,areverse,afade=t=in:d=0.04,areverse', dst], check=True)
    return dst

def path(name):
    """(file, placeholder?)"""
    if os.path.exists(f'{RAW}/{name}.wav') or os.path.exists(f'{NORM}/{name}.wav'): return norm(name), False
    f = f'{PH}/{name}.wav'
    if not os.path.exists(f):
        d = est(TXT[name])
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', f'anullsrc=r=48000:cl=mono', '-t', f'{d:.2f}', f], check=True)
    return f, True

def dur(name):
    f, _ = path(name)
    return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout)

_rec = {}
def asr_words(name):
    cj = f'{W}/vox_al/{name}.json'
    if os.path.exists(cj): return json.load(open(cj))
    import numpy as np, sherpa_onnx
    D = '/tmp/asr'; M = 'sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8'; P = f'{D}/{M}/'
    if 'r' not in _rec:
        _rec['r'] = sherpa_onnx.OfflineRecognizer.from_transducer(encoder=P + 'encoder.int8.onnx', decoder=P + 'decoder.int8.onnx',
            joiner=P + 'joiner.int8.onnx', tokens=P + 'tokens.txt', model_type='nemo_transducer', num_threads=2)
    a = subprocess.run(['ffmpeg', '-v', 'error', '-i', path(name)[0], '-ac', '1', '-ar', '16000', '-f', 's16le', '-'], capture_output=True).stdout
    x = np.frombuffer(a, np.int16).astype(np.float32) / 32768
    out = []
    # a pezzi da 20 s per avere i tempi delle parole
    n = 16000 * 20
    for i in range(0, len(x), n):
        st = _rec['r'].create_stream(); st.accept_waveform(16000, x[i:i + n]); _rec['r'].decode_stream(st)
        r = st.result
        for t, tok in zip(r.timestamps, r.tokens): out.append([round(i / 16000 + t, 3), tok])
    words = []
    for t, p in out:
        if p.startswith(' ') or not words: words.append([t, p.strip()])
        else: words[-1][1] += p
    json.dump(words, open(cj, 'w'), ensure_ascii=False)
    return words

def nrm(w):
    w = w.lower()
    w = re.sub(r"[^a-zàèéìòù0-9]", '', w)
    return w

def sentence_starts(name, sentences):
    """tempi (s dall'inizio della voce) in cui comincia ogni frase dello script. sentences: lista di testi (come nello script voce)"""
    f, ph = path(name)
    D = dur(name)
    sw = [[nrm(w) for w in s.split() if nrm(w)] for s in sentences]
    allw = [w for s in sw for w in s]
    idx = []; k = 0
    for s in sw: idx.append(k); k += len(s)
    if ph:
        return [round(idx[i] / max(1, len(allw)) * (D - 0.3), 3) for i in range(len(sw))], D, True
    words = asr_words(name)
    aw = [nrm(w[1]) for w in words]
    sm = difflib.SequenceMatcher(None, allw, aw, autojunk=False)
    mp = {}
    for a, b, n in sm.get_matching_blocks():
        for i in range(n): mp[a + i] = b + i
    starts = []
    for i, s in enumerate(sw):
        j = idx[i]
        # prima parola corrispondente tra le prime parole della frase, altrimenti interpola
        cand = [mp[j + q] - q for q in range(min(4, len(s))) if (j + q) in mp]
        if cand: b = max(0, min(cand)); b = min(b, len(words) - 1); starts.append(max(0.0, words[b][0] - 0.12))
        else:
            # vicino più prossimo
            prev = [mp[x] for x in range(j - 1, -1, -1) if x in mp][:1]
            starts.append(None if not prev else words[min(prev[0] + 1, len(words) - 1)][0])
    # riempi i None per interpolazione
    for i, v in enumerate(starts):
        if v is None: starts[i] = (starts[i - 1] if i else 0.0) + 1.0
    for i in range(1, len(starts)):
        if starts[i] < starts[i - 1] + 0.3: starts[i] = starts[i - 1] + 0.3
    return [round(x, 3) for x in starts], D, False

def split_sents(txt):
    return [s.strip() for s in re.split(r'(?<=[.?!:])\s+', txt) if s.strip()]

def cue_times(name, cues):
    """tempo (s dall'inizio voce) di ogni frase-indizio, cercata in ordine nel testo della voce"""
    toks = [nrm(w) for w in TXT[name].split()]
    toks = [t for t in toks if t]
    pos = []; start = 0
    for c in cues:
        cw = [nrm(w) for w in c.split() if nrm(w)]
        f = None
        for i in range(start, len(toks) - len(cw) + 1):
            if toks[i:i + len(cw)] == cw: f = i; break
        if f is None: raise ValueError(f'indizio non trovato in {name}: {c}')
        pos.append(f); start = f + 1
    f, ph = path(name); D = dur(name)
    if ph: return [round(p / len(toks) * (D - 0.3), 3) for p in pos], D, True
    words = asr_words(name); aw = [nrm(w[1]) for w in words]
    sm = difflib.SequenceMatcher(None, toks, aw, autojunk=False); mp = {}
    for a, b, n in sm.get_matching_blocks():
        for i in range(n): mp[a + i] = b + i
    out = []
    for p in pos:
        cand = [mp[p + q] - q for q in range(4) if (p + q) in mp]
        if cand: b = min(max(0, min(cand)), len(words) - 1); out.append(max(0.0, words[b][0] - 0.12))
        else: out.append(out[-1] + 1.0 if out else 0.0)
    return out, D, False
