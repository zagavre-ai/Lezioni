import os, sys, json, subprocess, re, math
sys.path.insert(0, '/tmp/w')
import numpy as np
from PIL import Image, ImageDraw
FPS = 30
B = '/tmp/w/build/'
os.makedirs(B, exist_ok=True)
VOX = '/home/user/Lezioni/scambio/storia-arte-V-lez08/vox/'
VOXR = '/tmp/w/voxr/'      # voci R2 (se presenti)
SUONI = '/home/user/Lezioni/kit/suoni/'
SIGLE = '/home/user/Lezioni/kit/sigle/'
VIDEO = '/tmp/w/video.mp4'
W, H = 1920, 1080

def run(c, **k):
    r = subprocess.run(c, capture_output=True, text=True, **k)
    if r.returncode: raise RuntimeError(r.stderr[-1200:])
    return r

def fr(t): return int(round(t * FPS))
def dur(f): return float(run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]).stdout)

def vox_path(nome):
    for d in (VOXR, VOX):
        if os.path.exists(d + nome + '.wav'): return d + nome + '.wav'
    raise FileNotFoundError(nome)

def lufs(f):
    r = run(['ffmpeg', '-nostats', '-i', f, '-af', 'ebur128=peak=true', '-f', 'null', '-'])
    m = re.findall(r'I:\s+(-?[\d.]+) LUFS', r.stderr)
    return float(m[-1]) if m else -70.0

def voce(nome, out=None):
    """voce Kore pulita: 48k stereo, dissolvenze 30 ms, -16 LUFS"""
    src = vox_path(nome); out = out or B + 'v_' + nome + '.wav'
    if os.path.exists(out) and os.path.getmtime(out) > os.path.getmtime(src): return out
    d = dur(src)
    tmp = out + '.t.wav'
    run(['ffmpeg', '-y', '-v', 'error', '-i', src, '-af', f'silenceremove=start_periods=1:start_threshold=-50dB:start_silence=0.05,afade=t=in:d=0.03,areverse,silenceremove=start_periods=1:start_threshold=-50dB:start_silence=0.05,afade=t=in:d=0.04,areverse', '-ar', '48000', '-ac', '2', tmp])
    g = -16 - lufs(tmp)
    run(['ffmpeg', '-y', '-v', 'error', '-i', tmp, '-af', f'volume={g}dB,alimiter=limit=0.85:level=disabled', '-ar', '48000', '-ac', '2', out])
    os.remove(tmp)
    return out

def jingle(nome, db=0.0):
    return (SUONI + nome + '.wav', db)

def mix(parts, total, out):
    """parts: [(file, offset_s, gain_db)] -> wav 48k stereo lungo esattamente total"""
    ins = []; fl = []
    for i, (f, off, g) in enumerate(parts):
        ins += ['-i', f]
        fl.append(f'[{i}:a]aformat=sample_rates=48000:channel_layouts=stereo,volume={g}dB,adelay={int(off*1000)}|{int(off*1000)}[a{i}]')
    lab = ''.join(f'[a{i}]' for i in range(len(parts)))
    fl.append(f'{lab}amix=inputs={len(parts)}:normalize=0,apad,atrim=0:{total:.4f}[o]')
    run(['ffmpeg', '-y', '-v', 'error'] + ins + ['-filter_complex', ';'.join(fl), '-map', '[o]', '-ar', '48000', '-ac', '2', '-c:a', 'pcm_s16le', out])
    return out

# ---------- tempi nella voce ----------
_VT = None
def _vt():
    global _VT
    if _VT is None:
        _VT = json.load(open('/tmp/w/voci_trasc.json'))
        for f in (VOXR,):
            p = '/tmp/w/voci_trasc_r2.json'
            if os.path.exists(p): _VT.update(json.load(open(p)))
    return _VT
def _norm(s): return re.sub(r'[^a-z0-9]', '', s.lower())
TESTI = {x['nome']: x['testo'] for x in json.load(open('/home/user/Lezioni/scambio/storia-arte-V-lez08/testi_voci.json'))}
def voce_tempi(nome, sub, dopo=0):
    """tempo (s, nella voce) in cui la voce dice `sub` (posizione nel testo, rifinita sui token ASR)"""
    testo = TESTI[nome]; i = testo.find(sub, dopo)
    if i < 0: raise KeyError((nome, sub))
    d = _vt()[nome]
    toks = [(t, w) for p in d['parti'] for t, w in p['tok']]
    asr = ''.join(w for _, w in toks)
    f = i / len(testo)
    pos = int(f * len(asr))
    # rifinitura: cerca la prima parola lunga di sub nell'ASR in una finestra
    key = None
    for w in re.findall(r"[A-Za-zÀ-ÿ]{5,}", sub):
        key = _norm(w)[:6]; break
    if key:
        na = ''.join(_norm(w) for _, w in toks)
        # mappa indici
        idx = [];
        for k, (_, w) in enumerate(toks):
            idx += [k] * len(_norm(w))
        c = int(f * len(na)); win = max(60, int(len(na) * 0.12))
        best = None
        for m in re.finditer(re.escape(key), na[max(0, c - win):c + win]):
            p = max(0, c - win) + m.start()
            if best is None or abs(p - c) < abs(best - c): best = p
        if best is not None and best < len(idx):
            return max(0.0, toks[idx[best]][0] - 0.05)
    k = min(len(toks) - 1, max(0, int(f * len(toks))))
    return max(0.0, toks[k][0] - 0.05)

# ---------- sequenze di fermi immagine ----------
def stills_list(states, nfr, name, blend=True, rgba=False):
    """states: [(frame_inizio, PIL.Image)] -> file lista concat; nfr = lunghezza in fotogrammi"""
    d = B + name + '/'; os.makedirs(d, exist_ok=True)
    states = sorted(states, key=lambda s: s[0])
    states[0] = (0, states[0][1])
    ents = []   # (png, nframes)
    def sv(img, k):
        p = d + f'{k}.png'
        (img if rgba else img.convert('RGB')).save(p, compress_level=1)
        return p
    paths = [sv(im, i) for i, (_, im) in enumerate(states)]
    cur = 0
    XF = 5
    plan = []  # (frame, path)
    for i, (f0, im) in enumerate(states):
        if blend and i > 0 and (f0 - states[i-1][0]) > 10:
            prev = states[i-1][1]
            for k in range(5):
                bl = Image.blend(prev.convert('RGBA'), im.convert('RGBA'), (k + 1) / 6)
                p = d + f'x{i}_{k}.png'
                (bl if rgba else bl.convert('RGB')).save(p, compress_level=1)
                plan.append((f0 - 2 + k, p))
            plan.append((f0 + 3, paths[i]))
        else:
            plan.append((f0, paths[i]))
    plan.sort(key=lambda x: x[0])
    # rimuove i duplicati di inizio
    lst = []
    for j, (f0, p) in enumerate(plan):
        f1 = plan[j+1][0] if j + 1 < len(plan) else nfr
        if f1 > f0: lst.append((p, f1 - f0))
    # lo stato i-esimo parte dopo le sfumature
    with open(d + 'l.txt', 'w') as fo:
        for p, n in lst: fo.write(f"file '{p}'\nduration {n/FPS:.5f}\n")
        fo.write(f"file '{lst[-1][0]}'\n")
    return d + 'l.txt'

MASK = '/tmp/w/cam_mask.png'
def _mask():
    if not os.path.exists(MASK):
        m = Image.new('L', (412 * 4, 309 * 4), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, 412 * 4 - 1, 309 * 4 - 1), 16 * 4, fill=255)
        m.resize((412, 309), Image.LANCZOS).save(MASK)
    return MASK

def prof_audio(iv, out):
    """audio del docente: passa-alto, riduzione leggera del rumore, dissolvenze 30 ms, -16 LUFS"""
    fl = []; S0 = max(0, math.floor(iv[0][0]) - 2); E0 = iv[-1][1] + 2
    for k, (a, b) in enumerate(iv):
        fl.append(f'[0:a]atrim={a-S0:.3f}:{b-S0:.3f},asetpts=PTS-STARTPTS[a{k}]')
    fl.append(''.join(f'[a{k}]' for k in range(len(iv))) + f'concat=n={len(iv)}:v=0:a=1,highpass=f=80,afftdn=nr=6:nf=-45,aformat=sample_rates=48000:channel_layouts=stereo[o]')
    tmp = out + '.t.wav'
    run(['ffmpeg', '-y', '-v', 'error', '-ss', str(S0), '-t', f'{E0-S0:.2f}', '-i', VIDEO, '-filter_complex', ';'.join(fl), '-map', '[o]', tmp])
    g = -16 - lufs(tmp)
    d = dur(tmp)
    # dissolvenze 30 ms ai bordi e a ogni taglio (i tagli cadono nel silenzio)
    run(['ffmpeg', '-y', '-v', 'error', '-i', tmp, '-af', f'volume={g}dB,alimiter=limit=0.88:level=disabled,afade=t=in:d=0.03,afade=t=out:st={d-0.04:.3f}:d=0.04', '-ar', '48000', '-ac', '2', '-c:a', 'pcm_s16le', out])
    os.remove(tmp)
    return out

def compose(out, nfr, audio, base=None, fg=None, fg_rgba=False, cam_iv=None, fg_gen=None):
    """base: 'bg' (sfondo animato) oppure None; fg: lista concat; fg_gen: generatore di immagini RGBA (pipe)"""
    ins = []; n = 0; fl = []
    if base == 'bg':
        ins += ['-stream_loop', '-1', '-i', '/tmp/w/bg.mp4']; n += 1
    if fg_gen is not None:
        ins += ['-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-']
    else:
        ins += ['-f', 'concat', '-safe', '0'] + (['-r', str(FPS)] if False else []) + ['-i', fg]
    nfg = n; n += 1
    if base == 'bg':
        fl.append(f'[0:v][{nfg}:v]overlay=format=auto:shortest=1[b]')
    else:
        fl.append(f'[{nfg}:v]fps={FPS},format=yuv420p[b]')
    last = 'b'
    if cam_iv:
        ncam = n
        for k, (a, b) in enumerate(cam_iv):
            ins += ['-ss', f'{a:.3f}', '-t', f'{b-a:.3f}', '-i', VIDEO]; n += 1
            fl.append(f'[{ncam+k}:v]setpts=PTS-STARTPTS,fps={FPS},crop=184:138:849:335,scale=412:309:flags=lanczos,unsharp=5:5:0.7:3:3:0.0,eq=contrast=1.05:saturation=1.06[c{k}]')
        fl.append(''.join(f'[c{k}]' for k in range(len(cam_iv))) + f'concat=n={len(cam_iv)}:v=1:a=0[w]')
        ins += ['-loop', '1', '-framerate', str(FPS), '-i', _mask()]; nm = n; n += 1
        fl.append(f'[w]format=rgba[w1];[{nm}:v]format=gray[m];[w1][m]alphamerge[wa]')
        fl.append(f'[b]format=yuv420p[b1];[b1][wa]overlay=1428:148:eof_action=pass:format=auto[o]')
        last = 'o'
    ins += ['-i', audio]; na = n; n += 1
    fl.append(f'[{last}]format=yuv420p,trim=end_frame={nfr},setpts=PTS-STARTPTS[v]')
    fl.append(f'[{na}:a]apad,atrim=0:{nfr/FPS:.5f},asetpts=PTS-STARTPTS[a]')
    cmd = ['ffmpeg', '-y', '-v', 'error'] + ins + ['-filter_complex', ';'.join(fl), '-map', '[v]', '-map', '[a]',
           '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '16', '-pix_fmt', 'yuv420p', '-r', str(FPS),
           '-c:a', 'pcm_s16le', '-ar', '48000', '-ac', '2', '-t', f'{nfr/FPS:.5f}', out]
    if fg_gen is None:
        run(cmd)
    else:
        p = subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=subprocess.PIPE)
        try:
            for im in fg_gen:
                p.stdin.write(im.convert('RGBA').tobytes())
        except BrokenPipeError:
            pass
        try: p.stdin.close()
        except Exception: pass
        err = p.stderr.read().decode(); p.wait()
        if p.returncode: raise RuntimeError(err[-1500:])
    return out

def nframes(f):
    return int(run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-count_packets', '-show_entries', 'stream=nb_read_packets', '-of', 'csv=p=0', f]).stdout.strip())

def ponte(prev, nxt, out, secs=1.0):
    """dissolvenza tra l'ultimo fotogramma del pezzo prima e il primo del pezzo dopo, con trans.wav"""
    a = out + '.a.png'; b = out + '.b.png'
    run(['ffmpeg', '-y', '-v', 'error', '-sseof', '-0.1', '-i', prev, '-frames:v', '1', '-update', '1', a])
    run(['ffmpeg', '-y', '-v', 'error', '-i', nxt, '-frames:v', '1', '-update', '1', b])
    n = fr(secs)
    au = mix([(SUONI + 'trans.wav', 0.0, -3)], n / FPS, out + '.wav')
    # afade finale della trans
    run(['ffmpeg', '-y', '-v', 'error', '-loop', '1', '-framerate', '30', '-t', str(secs), '-i', a, '-loop', '1', '-framerate', '30', '-t', str(secs), '-i', b, '-i', au,
         '-filter_complex', f'[0:v][1:v]xfade=transition=fade:duration={secs-0.1}:offset=0.05,format=yuv420p,trim=end_frame={n}[v];[2:a]afade=t=out:st={secs-0.35}:d=0.3[a]',
         '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '16', '-pix_fmt', 'yuv420p', '-r', '30', '-c:a', 'pcm_s16le', '-ar', '48000', '-ac', '2', '-t', f'{n/FPS:.5f}', out])
    for f in (a, b, out + '.wav'): os.remove(f)
    return out
