# -*- coding: utf-8 -*-
import json, os, re, subprocess, sys, math, glob, shutil
sys.path.insert(0, '/home/user/w/prod')
from contenuto import *
import slides as SLD, hh
W = '/home/user/w/prod/out'; os.makedirs(W, exist_ok=True)
SRC = '/home/user/w/lavoro/lez.mp4'
TR = json.load(open('/home/user/w/lavoro/trasc.json'))
VOX = '/home/user/w/prod/vox'; PH = W + '/vox_ph'; os.makedirs(PH, exist_ok=True); os.makedirs(VOX, exist_ok=True)
SND = '/home/user/Lezioni/kit/suoni'
FPS = 30
def sh(c, **k):
    r = subprocess.run(c, shell=isinstance(c, str), capture_output=True, text=True, **k)
    if r.returncode: raise RuntimeError(f"{c}\n{r.stderr[-1500:]}")
    return r.stdout
def dur(f): return float(sh(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]))
def fr(t): return int(round(t * FPS))
# ---------------- voci ----------------
def vreal(n): return os.path.exists(f'{VOX}/{n}.wav')
def vwav(n):
    if vreal(n): return f'{VOX}/{n}.wav'
    p = f'{PH}/{n}.wav'
    if not os.path.exists(p):
        d = max(1.5, len(VOCI[n].split()) / 2.55)
        sh(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', f'anullsrc=r=48000:cl=mono', '-t', f'{d:.2f}', p])
    return p
def vdur(n): return dur(vwav(n))
def asr(n):
    """ASR della voce reale: lista (parola, inizio, fine) ; None per segnaposto"""
    if not vreal(n): return None
    j = f'{W}/asr/{n}.json'
    if not os.path.exists(j):
        os.makedirs(f'{W}/asr', exist_ok=True)
        sh(['python3', '/home/user/Lezioni/kit/tools/trascrivi.py', f'{VOX}/{n}.wav', f'{W}/asr/{n}'])
    out = []
    for s in json.load(open(j)):
        for t, p in s['parole']: out.append((p, t))
    return out
def vtime(n, frac):
    """tempo (s) nella voce n alla frazione di caratteri frac"""
    d = vdur(n); a = asr(n)
    if not a: return frac * d
    cum = [0]; 
    for p, t in a: cum.append(cum[-1] + len(p) + 1)
    tot = cum[-1]; x = frac * tot
    for i in range(len(a)):
        if cum[i + 1] > x:
            f = (x - cum[i]) / max(1, cum[i + 1] - cum[i]); t0 = a[i][1]; t1 = a[i + 1][1] if i + 1 < len(a) else d
            return t0 + f * (t1 - t0)
    return d
def vlines(n, pezzi):
    """pezzi = lista testi in ordine che compongono VOCI[n] (separati da spazio) -> tempo di inizio di ciascuno"""
    full = VOCI[n]; pos = 0; out = []
    for p in pezzi:
        i = full.find(p, pos); 
        if i < 0: i = pos
        out.append(vtime(n, i / len(full))); pos = i + len(p)
    return out
# ---------------- prof ----------------
def seg(i): return TR[i]
def wordtime(i, w):
    for j in (i, i + 1):
        toks = TR[j]['parole']; txt = ''.join(p for _, p in toks).lower(); pos = []; c = 0
        for t, p in toks: pos.append((c, t)); c += len(p)
        m = re.search(r'(?<![a-zà-ù])' + re.escape(w.lower()) + r'(?![a-zà-ù])', txt)
        if m:
            tt = [t for cc, t in pos if cc <= m.start()]
            return tt[-1]
    raise KeyError((i, w))
def prof_cuts(a, b):
    """intervalli sorgente (s0,s1) per i segmenti a..b: pause > 1.2 s portate a 0.6 s. Restituisce [(s0,s1)]"""
    s0 = max(TR[a]['inizio'] - 0.15, (TR[a - 1]['fine'] + 0.05) if a > 0 else 0)
    iv = []; cur = s0
    for i in range(a, b):
        gap = TR[i + 1]['inizio'] - TR[i]['fine']
        if gap > 1.2:
            iv.append((cur, TR[i]['fine'] + 0.3)); cur = TR[i + 1]['inizio'] - 0.3
    end = TR[b]['fine'] + 0.25
    if b + 1 < len(TR): end = min(end, TR[b + 1]['inizio'] - 0.05)
    iv.append((cur, end))
    return iv
def src2out(iv, t):
    o = 0
    for s0, s1 in iv:
        if t <= s1: return o + max(0, t - s0)
        o += s1 - s0
    return o

# ---------------- audio prof: pulizia + guadagno ----------------
AF_PROF = "highpass=f=70,afftdn=nr=6:nf=-50:tn=0"
def lufs(f, flt=None):
    cmd = ['ffmpeg', '-nostats', '-i', f] + (['-af', flt + ',ebur128=peak=true'] if flt else ['-af', 'ebur128=peak=true']) + ['-f', 'null', '-']
    r = subprocess.run(cmd, capture_output=True, text=True).stderr
    m = re.findall(r'I:\s+(-?[\d.]+) LUFS', r); p = re.findall(r'Peak:\s+(-?[\d.]+) dBFS', r)
    return float(m[-1]), float(p[-1]) if p else None
def prof_gain():
    j = W + '/prof_gain.json'
    if os.path.exists(j): return json.load(open(j))['g']
    i, p = lufs(SRC, AF_PROF); g = -16 - i
    json.dump({'lufs_prima': i, 'g': g}, open(j, 'w')); return g
# ---------------- cerchio ----------------
CX, CY, CR = 810, 437, 30      # centro e raggio del tondino nel video sorgente (852x480)
DIA = 280; CPOS = (1540, 140)
def make_masks():
    from PIL import Image, ImageDraw, ImageFilter
    S = 4; m = Image.new('L', (DIA * S, DIA * S), 0); ImageDraw.Draw(m).ellipse((0, 0, DIA * S - 1, DIA * S - 1), fill=255)
    m.resize((DIA, DIA), Image.LANCZOS).save(W + '/mask.png')
    r = Image.new('RGBA', (DIA + 40, DIA + 40), (0, 0, 0, 0)); d = ImageDraw.Draw(r)
    sh_ = Image.new('RGBA', r.size, (0, 0, 0, 0)); ImageDraw.Draw(sh_).ellipse((20 + 4, 20 + 8, 20 + DIA + 4, 20 + DIA + 8), fill=(70, 80, 100, 90))
    sh_ = sh_.filter(ImageFilter.GaussianBlur(9)); r = Image.alpha_composite(r, sh_)
    big = Image.new('RGBA', (r.width * S, r.height * S), (0, 0, 0, 0)); ImageDraw.Draw(big).ellipse((20 * S, 20 * S, (20 + DIA) * S - 1, (20 + DIA) * S - 1), outline=(32, 96, 175, 255), width=7 * S)
    r = Image.alpha_composite(r, big.resize(r.size, Image.LANCZOS)); r.save(W + '/ring.png')
make_masks()
# ---------------- stati -> video di fermi immagine ----------------
def stills_list(states, path):
    """states = [(png, frames)] -> file concat; ritorna n. frame totale"""
    with open(path, 'w') as f:
        for p, n in states: f.write(f"file '{p}'\nduration {n/FPS:.6f}\n")
        f.write(f"file '{states[-1][0]}'\n")
    return sum(n for _, n in states)
def shots(jobs):
    jobs = [j for j in jobs if not os.path.exists(j['png'])]
    if not jobs: return
    json.dump(jobs, open(W + '/shots.json', 'w'))
    env = dict(os.environ, NODE_PATH=sh('npm root -g').strip())
    r = subprocess.run(['node', '/home/user/w/prod/shot.js', W + '/shots.json'], capture_output=True, text=True, env=env)
    if r.returncode: raise RuntimeError(r.stderr[-1500:])
def wr(name, htmlstr):
    p = f'{W}/h/{name}.html'; os.makedirs(f'{W}/h', exist_ok=True); open(p, 'w').write(htmlstr); return p
FADE = 0.3
ENC = ['-c:v', 'libx264', '-preset', 'veryfast', '-crf', '16', '-pix_fmt', 'yuv420p', '-r', '30', '-c:a', 'pcm_s16le', '-ar', '48000', '-ac', '2']
def trans_filter(label_in, at=0.0, vol=0.5, d=1.0):
    return f"[{label_in}]atrim=0:{d},afade=t=out:st={d-0.3:.2f}:d=0.3,volume={vol},adelay={int(at*1000)}|{int(at*1000)}"

# ---------------- pezzo PROF ----------------
PREROLL = 1.0
def prof_events(arg):
    """ritorna (iv, slides[(sl, [(t_out_start_card)])], dur_out_tot)"""
    a, b = [(x[2], x[3]) for x in ARGOMENTI if x[0] == arg][0]
    iv = prof_cuts(a, b); tot = sum(e - s for s, e in iv)
    sls = [s for s in SLD.S if s['arg'] == arg]
    out = []
    for j, s in enumerate(sls):
        t0 = TR[s['s']]['inizio'] - 0.15 if j > 0 else iv[0][0]
        cards = []
        for (sg, w, txt) in s['cards']:
            t = (wordtime(sg, w) if w else TR[sg]['inizio']) - 0.1
            cards.append(PREROLL + src2out(iv, max(t, iv[0][0])))
        out.append((s, PREROLL + src2out(iv, max(t0, iv[0][0])) if j > 0 else 0.0, cards))
    return iv, out, tot + PREROLL
def build_prof(arg, pag0):
    outp = f'{W}/p_prof{arg}.mkv'
    if os.path.exists(outp): return outp
    iv, evs, total = prof_events(arg); argt = [x[1] for x in ARGOMENTI if x[0] == arg][0]
    total_f = fr(total); states = []; jobs = []; seq = []
    for j, (s, st0, cards) in enumerate(evs):
        end = evs[j + 1][1] if j + 1 < len(evs) else total
        pag = pag0 + j
        ev = [(0, 0)]  # (frame_start, state_key)
        timeline = []  # (t, nvis, act, alpha)
        for i, ct in enumerate(cards):
            if i == 0: ct = max(ct, st0) if j == 0 else st0 + 0.0
            for a_, dt in ((0.33, 0.0), (0.7, 0.07)): timeline.append((ct + dt, i + 1, i, a_))
            timeline.append((ct + 0.14, i + 1, i, 1.0))
        seq.append((st0 if j > 0 else 0.0, 0, -1, 1.0, s, pag))
        for (t, nv, ac, al) in timeline: seq.append((max(t, st0), nv, ac, al, s, pag))
    # trasforma in stati con durata
    seq.sort(key=lambda x: x[0])
    for k, (t, nv, ac, al, s, pag) in enumerate(seq):
        tn = seq[k + 1][0] if k + 1 < len(seq) else total
        n = fr(tn) - fr(t)
        if n <= 0: continue
        key = f"s{arg}_{SLD.S.index(s)}_{nv}_{ac}_{int(al*100)}"
        png = f'{W}/st/{key}.png'; os.makedirs(f'{W}/st', exist_ok=True)
        jobs.append(dict(html=wr(key, hh.slide_html(argt, s, nv, ac, al, pag)), png=png))
        states.append((png, n))
    shots(jobs)
    # allinea il totale
    tot_f = sum(n for _, n in states)
    if tot_f != total_f: states[-1] = (states[-1][0], states[-1][1] + total_f - tot_f)
    lst = f'{W}/l_prof{arg}.txt'; stills_list(states, lst)
    # sorgente
    s_first = iv[0][0] - 0.5; s_last = iv[-1][1] + 0.5
    vf = []; af = []; n = len(iv)
    for i, (s0, s1) in enumerate(iv):
        a0, a1 = s0 - s_first, s1 - s_first; L = s1 - s0
        vf.append(f"[1:v]trim={a0:.3f}:{a1:.3f},setpts=PTS-STARTPTS,crop=2*{CR}:2*{CR}:{CX-CR}:{CY-CR},fps=30[v{i}]")
        af.append(f"[1:a]atrim={a0:.3f}:{a1:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.015,afade=t=out:st={max(0,L-0.015):.3f}:d=0.015[a{i}]")
    g = prof_gain()
    fc = ";".join(vf + af) + ";" + "".join(f"[v{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=0[cv];" + "".join(f"[a{i}]" for i in range(n)) + f"concat=n={n}:v=0:a=1[ca];"
    fc += f"[ca]{AF_PROF},volume={g:.2f}dB,adelay={int(PREROLL*1000)}|{int(PREROLL*1000)},apad[pa];"
    fc += trans_filter('2:a', 0, 0.45, 1.0) + "[tr];[pa][tr]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.89[aa];"
    fc += (f"[cv]scale={DIA}:{DIA}:flags=lanczos,eq=contrast=1.05:saturation=1.12:brightness=0.02,unsharp=5:5:0.7,format=rgba[cs];"
           f"[3:v]format=gray[mk];[cs][mk]alphamerge[cc];"
           f"[0:v]fps=30,format=rgba[bg];[bg][4:v]overlay={CPOS[0]-20}:{CPOS[1]-20}:format=auto:enable='gte(t,{PREROLL-0.1})'[b2];"
           f"[cc]fade=t=in:st=0:d=0.25:alpha=1,setpts=PTS+{PREROLL}/TB[ccs];[b2][ccs]overlay={CPOS[0]}:{CPOS[1]}:eof_action=pass:format=auto[o1];"
           f"[o1]fade=t=in:d={FADE}:color=white,fade=t=out:st={total-FADE:.3f}:d={FADE}:color=white,format=yuv420p[vo]")
    cmd = ['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-ss', f'{s_first:.3f}', '-t', f'{s_last-s_first:.3f}', '-i', SRC,
           '-i', f'{SND}/trans.wav', '-loop', '1', '-i', W + '/mask.png', '-loop', '1', '-i', W + '/ring.png',
           '-filter_complex', fc, '-map', '[vo]', '-map', '[aa]', '-t', f'{total:.3f}'] + ENC + [outp]
    sh(cmd)
    return outp
