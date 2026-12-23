# libreria di montaggio: render delle schede HTML, voci (reali o segnaposto), audio, pezzi della prof
import json, os, re, subprocess, hashlib, io, math, wave
from playwright.sync_api import sync_playwright
P = '/tmp/w/prod/'; W = '/tmp/w/work/'
VOX = P + 'vox/'          # voci reali: NOME.wav (+ NOME.json trascrizione parola per parola)
SEG = P + 'seg/'          # pezzi montati
os.makedirs(SEG, exist_ok=True); os.makedirs(VOX, exist_ok=True); os.makedirs(P + 'ph/', exist_ok=True)
MAP = json.load(open(P + 'mappa.json'))
TR = json.load(open(W + 'trasc.json'))

def sh(c, **k): return subprocess.run(c, capture_output=True, text=True, **k)
def dur_file(f): return float(sh(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]).stdout)

# ---------- tempo: sorgente -> compresso ----------
def C(t):
    for a, b, off in MAP['seg']:
        if a <= t <= b: return off + (t - a)
    # nel taglio: va all'inizio del tratto seguente
    for a, b, off in MAP['seg']:
        if t < a: return off
    return MAP['durata']

def seg_t(i, frac=0.0):
    s = TR[i]; ws = s['parole']
    if frac <= 0: return s['inizio']
    k = min(len(ws) - 1, int(len(ws) * frac)); return ws[k][0]

# ---------- voci ----------
def voce_testo(nome):
    from voci_testi import V
    return V[nome]
def stima(nome): return max(2.0, len(voce_testo(nome).split()) / 2.5)
def voce_reale(nome): return os.path.exists(VOX + nome + '.wav')
def voce_dur(nome): return dur_file(VOX + nome + '.wav') if voce_reale(nome) else stima(nome)
def voce_wav(nome):
    if voce_reale(nome): return VOX + nome + '.wav'
    f = P + f'ph/{nome}.wav'
    if not os.path.exists(f):
        sh(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=stereo', '-t', f'{stima(nome):.2f}', f])
    return f
def voce_parole(nome):
    """tempi parola per parola della voce reale (trascritta con trascrivi.py); None se segnaposto"""
    j = VOX + nome + '.json'
    if voce_reale(nome) and os.path.exists(j):
        d = json.load(open(j)); return [(t, w) for s in d for t, w in s['parole']]
    return None
def t_marker(nome, marker, testo=None):
    """secondi, dall'inizio della voce, in cui comincia il testo che inizia con `marker`"""
    testo = testo or voce_testo(nome)
    marker = marker.replace('’', "'")
    i = testo.find(marker)
    if i < 0: i = testo.lower().find(marker.lower())
    assert i >= 0, (nome, marker)
    nw = len(testo[:i].split()); tot = len(testo.split()); D = voce_dur(nome)
    pw = voce_parole(nome)
    if pw:
        # allinea per parole: stima l'indice nella trascrizione in proporzione, poi cerca la prima parola del marker nei dintorni
        k = int(round(nw * len(pw) / tot)); first = re.sub(r'\W', '', marker.split()[0]).lower()
        best = None
        for j in range(max(0, k - 8), min(len(pw), k + 9)):
            if re.sub(r'\W', '', pw[j][1]).lower().startswith(first[:4]) and (best is None or abs(j - k) < abs(best - k)): best = j
        j = best if best is not None else min(k, len(pw) - 1)
        return pw[j][0]
    return D * nw / tot

# ---------- render HTML ----------
_pw = None; _br = None
def _page():
    global _pw, _br
    if _br is None:
        _pw = sync_playwright().start(); _br = _pw.chromium.launch(executable_path='/opt/pw-browsers/chromium', args=['--no-sandbox'])
    pg = _br.new_page(viewport={'width': 1920, 'height': 1080}); return pg

def eventi(data):
    ev = set()
    def walk(o):
        if isinstance(o, dict):
            for k, v in o.items():
                if k in ('t0', 't1') and isinstance(v, (int, float)): ev.add(float(v))
                else: walk(v)
        elif isinstance(o, list):
            for x in o: walk(x)
    walk(data); return sorted(ev)

def render_video(data, durata, out, fps=30, key=None):
    """rende la scheda a 30 fps: fotogrammi nuovi solo dove qualcosa si muove (finestre intorno agli eventi)"""
    h = hashlib.md5((json.dumps(data, sort_keys=True) + f'{durata:.3f}' + open(P + 'scena.html').read()).encode()).hexdigest()[:10]
    if os.path.exists(out) and os.path.exists(out + '.h') and open(out + '.h').read() == h: return out
    dark = data.get('type') == 'dark'
    ev = eventi(data); win = [(0, 1.8)] + [(e - 0.5, e + 0.8) for e in ev]
    ends = sorted(set([0.0] + [b for a, b in win]))
    pg = _page(); pg.goto('file://' + P + 'scena.html'); pg.wait_for_timeout(300)
    pg.evaluate('d=>setup(d)', data); pg.wait_for_timeout(200)
    n = int(round(durata * fps)); cache = {}; last = None
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'image2pipe', '-framerate', str(fps), '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '15', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
    for i in range(n):
        t = i / fps
        if any(a <= t <= b for a, b in win): q = round(t, 4)
        elif dark: q = math.floor(t * 8) / 8
        else: q = max([e for e in ends if e <= t] or [0.0])
        if q not in cache:
            pg.evaluate(f'render({q})'); cache = {q: pg.screenshot(type='jpeg', quality=93)} if len(cache) > 3 else {**cache, q: pg.screenshot(type='jpeg', quality=93)}
        ff.stdin.write(cache[q])
    ff.stdin.close(); ff.wait(); pg.close(); open(out + '.h', 'w').write(h); return out

def scatto(data, t, out):
    pg = _page(); pg.goto('file://' + P + 'scena.html'); pg.wait_for_timeout(300)
    pg.evaluate('d=>setup(d)', data); pg.wait_for_timeout(200); pg.evaluate(f'render({t})'); pg.screenshot(path=out); pg.close()

def misura_layout(data):
    """controllo del layout: ritorna difetti (card che escono, sovrapposizioni con la colonna destra)"""
    pg = _page(); pg.goto('file://' + P + 'scena.html'); pg.wait_for_timeout(300)
    pg.evaluate('d=>setup(d)', data)
    r = pg.evaluate('''()=>{const o=[];document.querySelectorAll('.card,.n,.im,.tt').forEach(e=>{const r=e.getBoundingClientRect();if(r.width==0)return;
       o.push([e.className.slice(0,12),Math.round(r.left),Math.round(r.top),Math.round(r.right),Math.round(r.bottom),(e.innerText||'').slice(0,28)])});return o}''')
    pg.close(); return r

# ---------- audio ----------
def mix_audio(items, durata, out, extra=''):
    """items = [(wav, inizio_s, gain)] -> wav stereo 48k lungo `durata`"""
    if not items:
        sh(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=stereo', '-t', f'{durata:.3f}', out]); return
    ins = []; fl = []
    for k, (w, st, g) in enumerate(items):
        d = dur_file(w); ins += ['-i', w]
        fl.append(f'[{k}:a]aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d=0.03,afade=t=out:st={max(0, d - 0.04):.3f}:d=0.04,volume={g},adelay={int(st * 1000)}|{int(st * 1000)}[a{k}]')
    fc = ';'.join(fl) + ';' + ''.join(f'[a{k}]' for k in range(len(items))) + f'amix=inputs={len(items)}:normalize=0:duration=longest,apad,atrim=0:{durata:.3f}[a]'
    r = sh(['ffmpeg', '-v', 'error', '-y'] + ins + ['-filter_complex', fc, '-map', '[a]', '-ar', '48000', '-ac', '2', out])
    if r.returncode: raise RuntimeError(r.stderr[-600:])

def mux(video, audio, out):
    r = sh(['ffmpeg', '-v', 'error', '-y', '-i', video, '-i', audio, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'pcm_s16le', '-shortest', out])
    if r.returncode: raise RuntimeError(r.stderr[-600:])

SUONI = '/home/user/Lezioni/kit/suoni/'
