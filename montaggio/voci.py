from lib import *
_rec = None
def _load():
    global _rec
    if _rec: return _rec
    import sherpa_onnx
    D = '/tmp/asr'; M = 'sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8'; P = f'{D}/{M}/'
    _rec = sherpa_onnx.OfflineRecognizer.from_transducer(encoder=P + 'encoder.int8.onnx', decoder=P + 'decoder.int8.onnx', joiner=P + 'joiner.int8.onnx',
            tokens=P + 'tokens.txt', model_type='nemo_transducer', num_threads=4)
    return _rec

def asr_words(wav):
    cj = f'{W}/aud/asr_{os.path.basename(wav)}.json'
    if os.path.exists(cj): return json.load(open(cj))
    rec = _load()
    a = subprocess.run(['ffmpeg', '-v', 'error', '-i', wav, '-vn', '-ac', '1', '-ar', '16000', '-f', 's16le', '-'], capture_output=True, check=True).stdout
    x = np.frombuffer(a, np.int16).astype(np.float32) / 32768
    out = []
    CH = 16000 * 20
    for off in range(0, len(x), CH):
        ch = x[off:off + CH]
        if len(ch) < 1600: continue
        st = rec.create_stream(); st.accept_waveform(16000, ch); rec.decode_stream(st); r = st.result
        for t, w in zip(r.timestamps, r.tokens): out.append([round(off / 16000 + t, 2), w])
    W_ = []
    for t, w in out:
        if w.startswith(' ') or not W_: W_.append([t, w.strip()])
        else: W_[-1][1] += w
    json.dump(W_, open(cj, 'w'), ensure_ascii=False)
    return W_

def sentences(text):
    parts = re.split(r'(?<=[.!?])\s+', text.strip())
    return [p for p in parts if p]

def starts(wav, sents):
    """tempo di inizio di ogni frase nella voce, dalle parole riconosciute (fallback: proporzionale)"""
    Wd = asr_words(wav); d = dur(wav)
    toks = [norm(w) for _, w in Wd]
    tot = sum(len(s) for s in sents); acc = 0; res = []; ptr = 0
    for s in sents:
        fw = [norm(x) for x in s.split()[:3]]
        found = None
        for i in range(ptr, len(toks)):
            if toks[i][:4] == fw[0][:4] and (len(fw) < 2 or i + 1 >= len(toks) or toks[i + 1][:3] == fw[1][:3] or True):
                if len(fw) > 1 and i + 1 < len(toks) and toks[i + 1][:3] != fw[1][:3]: continue
                found = i; break
        if found is None: t = d * acc / tot
        else: t = Wd[found][0]; ptr = found + 1
        res.append(max(0.0, t - 0.05) if found is not None else t)
        acc += len(s)
    for i in range(1, len(res)):          # monotona
        if res[i] <= res[i - 1]: res[i] = res[i - 1] + 0.5
    return res, d
