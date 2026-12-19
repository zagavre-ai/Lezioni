import os, json, re, subprocess, hashlib, html, wave
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.abspath(__file__))
W = os.environ.get('LAV', '/tmp/claude-0/s/lav')
SRC = f'{W}/LEZIONE.10.IL.LINGUAGGIO.E.LE.SUE.FORME.mp4'
IMG = f'{W}/img'; PZ = f'{W}/pezzi'; VOX = f'{W}/vox'
for d in (IMG, PZ, VOX): os.makedirs(d, exist_ok=True)
KIT = os.path.join(ROOT, '..', 'kit')
SND = KIT + '/suoni'
FPS = 30
BLU, NOTTE, GIALLO = '#2060AF', '#0B1530', '#FFE600'
LOGO = open(ROOT + '/logo.svg').read()
LOGO_URI = 'data:image/svg+xml;utf8,' + LOGO.replace('#', '%23').replace('"', "'")
FONTS = ''.join(f"@font-face{{font-family:'{n}';src:url('file://{os.path.abspath(KIT)}/caratteri/{f}');font-weight:{w}}}" for n, f, w in [
    ('Bricolage', 'BricolageGrotesque-ExtraBold.ttf', 800), ('Figtree', 'Figtree-Regular.ttf', 400), ('Figtree', 'Figtree-Medium.ttf', 500),
    ('Figtree', 'Figtree-SemiBold.ttf', 600), ('Figtree', 'Figtree-Bold.ttf', 700), ('Figtree', 'Figtree-ExtraBold.ttf', 800)])
BASE_CSS = FONTS + f"""*{{box-sizing:border-box;margin:0;padding:0}}body{{width:1920px;height:1080px;overflow:hidden;font-family:Figtree;color:{NOTTE};position:relative}}
.abs{{position:absolute}}"""
esc = html.escape

_pw = None; _br = None; _pg = None
def page():
    global _pw, _br, _pg
    if _pg is None:
        _pw = sync_playwright().start(); _br = _pw.chromium.launch(executable_path='/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell', args=['--no-sandbox'])
        _pg = _br.new_page(viewport={'width': 1920, 'height': 1080})
    return _pg
def shot(body, out, css='', bg='#fff', transp=False, js=None):
    """body = HTML; salva PNG 1920x1080 (se transp, sfondo trasparente). Ritorna il risultato di js."""
    pg = page()
    pg.set_content(f'<html><head><meta charset="utf-8"><style>{BASE_CSS}{css}</style></head><body style="background:{"transparent" if transp else bg}">{body}</body></html>')
    pg.evaluate('document.fonts.ready')
    pg.wait_for_timeout(60)
    r = pg.evaluate(js) if js else None
    pg.screenshot(path=out, omit_background=transp)
    return r

def sh(c, **k):
    r = subprocess.run(c, capture_output=True, text=True, **k)
    if r.returncode: raise RuntimeError(' '.join(map(str, c))[:300] + '\n' + r.stderr[-800:])
    return r
def dur(f):
    return float(sh(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]).stdout)

# ---------- voci ----------
SEGNAPOSTO = set()
def stima(testo): return max(2.0, len(testo.split()) / 2.55 + 0.6)
def voce(nome, frasi):
    """ritorna (percorso wav, durata, [inizio di ogni frase]); se la voce non c'è, crea un segnaposto muto di durata stimata"""
    f = f'{VOX}/{nome}.wav'
    if os.path.exists(f):
        d = dur(f)
        return f, d, tempi_frasi(nome, f, frasi, d)
    SEGNAPOSTO.add(nome)
    ds = [stima(x) for x in frasi]; d = sum(ds)
    f = f'{VOX}/_segnaposto_{nome}.wav'
    if not os.path.exists(f): sh(['ffmpeg', '-y', '-v', 'error', '-f', 'lavfi', '-i', f'anullsrc=r=48000:cl=mono', '-t', f'{d:.2f}', f])
    t = 0; st = []
    for x in ds: st.append(t); t += x
    return f, d, st

def tempi_frasi(nome, f, frasi, d):
    c = f'{VOX}/{nome}.tempi.json'
    if os.path.exists(c): return json.load(open(c))
    try:
        W_ = parole_asr(f)
        st = allinea(frasi, W_, d)
    except Exception as e:
        print('allineamento di riserva per', nome, e)
        tot = sum(len(x) for x in frasi); t = 0; st = []
        for x in frasi: st.append(d * t / tot); t += len(x)
    json.dump(st, open(c, 'w')); return st

_rec = None
def parole_asr(f):
    global _rec
    import numpy as np, sherpa_onnx
    D = '/tmp/asr'; M = 'sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8'; P = f'{D}/{M}/'
    if _rec is None:
        _rec = sherpa_onnx.OfflineRecognizer.from_transducer(encoder=P + 'encoder.int8.onnx', decoder=P + 'decoder.int8.onnx', joiner=P + 'joiner.int8.onnx', tokens=P + 'tokens.txt', model_type='nemo_transducer', num_threads=4)
    a = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', '16000', '-f', 's16le', '-'], capture_output=True, check=True).stdout
    x = np.frombuffer(a, np.int16).astype(np.float32) / 32768
    out = []
    cfg = sherpa_onnx.VadModelConfig(); cfg.silero_vad.model = f'{D}/silero_vad.onnx'
    cfg.silero_vad.min_silence_duration = 0.35; cfg.silero_vad.max_speech_duration = 20; cfg.sample_rate = 16000
    vad = sherpa_onnx.VoiceActivityDetector(cfg, buffer_size_in_seconds=120)
    def svuota():
        while not vad.empty():
            sg = vad.front; t0 = sg.start / 16000; st = _rec.create_stream(); st.accept_waveform(16000, sg.samples); _rec.decode_stream(st); r = st.result
            for t, tok in zip(r.timestamps, r.tokens): out.append((t0 + t, tok))
            vad.pop()
    for i in range(0, len(x), 512):
        vad.accept_waveform(x[i:i + 512]); svuota()
    vad.flush(); svuota()
    words = []
    for t, tok in out:
        if tok.startswith('▁') or tok.startswith(' ') or not words: words.append([t, tok.lstrip('▁ ')])
        else: words[-1][1] += tok
    return words

def norm(s): return re.sub(r'[^a-zàèéìòù0-9]', '', s.lower())
def allinea(frasi, words, d):
    st = []; j = 0
    for k, fr in enumerate(frasi):
        w0 = [norm(x) for x in fr.split()][:3]
        best = None
        for i in range(j, len(words)):
            if norm(words[i][1])[:4] == w0[0][:4] and (len(w0) < 2 or i + 1 >= len(words) or norm(words[i + 1][1])[:3] == w0[1][:3] or k == 0):
                best = i; break
        if best is None:
            st.append(None); continue
        st.append(max(0.0, words[best][0] - 0.05)); j = best + 1
    # riempi i buchi con interpolazione
    n = len(st)
    for i in range(n):
        if st[i] is None:
            a = next((st[x] for x in range(i - 1, -1, -1) if st[x] is not None), 0.0)
            b = next((st[x] for x in range(i + 1, n) if st[x] is not None), d)
            st[i] = a + (b - a) * 0.5
    st[0] = 0.0
    return st

# ---------- video ----------
VENC = ['-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-pix_fmt', 'yuv420p', '-r', '30', '-g', '60', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-ac', '2', '-movflags', '+faststart']
def stati_a_video(stati, out, w=1920, h=1080):
    """stati = [(png, durata_s)] -> mp4 muto (concat). Durate arrotondate ai fotogrammi."""
    lst = out + '.txt'; tot = 0; L = []
    for p, d in stati:
        n = max(1, round(d * FPS)); tot += n
        L.append(f"file '{p}'\nduration {n / FPS:.5f}\n")
    L.append(f"file '{stati[-1][0]}'\n")
    open(lst, 'w').write(''.join(L))
    sh(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-vf', f'fps={FPS},format=yuv420p', '-frames:v', str(tot), '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '17', '-an', out])
    return tot / FPS

VENCV = ['-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-pix_fmt', 'yuv420p', '-r', '30', '-g', '60', '-an']
def fr(t): return round(t * FPS) / FPS
def out2(vlab, alab, total, out):
    return ['-map', vlab, '-t', f'{total:.4f}'] + VENCV + [out, '-map', alab, '-t', f'{total:.4f}', '-c:a', 'pcm_s16le', '-ar', '48000', '-ac', '2', out[:-4] + '.wav']
